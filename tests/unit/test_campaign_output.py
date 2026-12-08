"""Reproduction output must not overwrite the stored campaign."""

from __future__ import annotations

from pathlib import Path

import pytest

from pnp_research.analysis import campaign


def test_reproduction_write_leaves_historical_raw_untouched(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    historical = tmp_path / "results" / "raw" / "E001.json"
    historical.parent.mkdir(parents=True)
    historical.write_text("original-campaign\n", encoding="utf-8")
    summary = tmp_path / "results" / "processed" / "campaign_summary.json"
    summary.parent.mkdir(parents=True)
    summary.write_text('{"campaign_seconds": 0.535}\n', encoding="utf-8")
    prereg = tmp_path / "prereg.yaml"
    prereg.write_text("experiment_id: E009\n", encoding="utf-8")

    campaign.OUTPUT_ROOT = campaign.reproduction_directory("unit-run")
    campaign._write(
        "E009",
        prereg,
        {"git_commit": "not-a-real-commit", "experiment_id": "E009"},
    )

    assert historical.read_text(encoding="utf-8") == "original-campaign\n"
    assert summary.read_text(encoding="utf-8") == '{"campaign_seconds": 0.535}\n'
    written = tmp_path / "results" / "reproductions" / "unit-run" / "raw" / "E009.json"
    assert written.is_file()
    assert not (tmp_path / "reproducibility" / "checksums.sha256").exists()


def test_historical_raw_path_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    historical = tmp_path / "results" / "raw" / "E001.json"
    historical.parent.mkdir(parents=True)
    historical.write_text("keep\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="historical evidence"):
        campaign._assert_not_historical(historical)
    assert historical.read_text(encoding="utf-8") == "keep\n"


def test_reproduction_id_rejects_a_path_separator(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(campaign, "ROOT", tmp_path)
    with pytest.raises(ValueError):
        campaign.reproduction_directory("../raw")
