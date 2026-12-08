# Release records

These files document how the private research repository became this public one. They are kept for provenance. None of them changes a research conclusion.

| File | What it records |
|---|---|
| [PUBLIC_RELEASE_PROVENANCE.md](PUBLIC_RELEASE_PROVENANCE.md) | The map from private commit ids to public commit ids. Raw results under `results/raw/` still carry the private ids; this file links them. |
| [FINAL_PUBLIC_RELEASE_REPORT.md](FINAL_PUBLIC_RELEASE_REPORT.md) | The final pre-release check and the noreply author address. |
| [PUBLICATION_READINESS_REPORT.md](PUBLICATION_READINESS_REPORT.md) | The earlier publication audit that preceded the final check. |
| [RELEASE_NOTES.md](RELEASE_NOTES.md) | Notes for the `1.0.0-research-closeout` release. |

In short: the public history was rewritten with `git filter-repo` to remove machine identifiers (usernames, a hostname, a GPU device id, absolute paths). That changed every commit id. Mathematical content and the original experiment JSON were not changed.
