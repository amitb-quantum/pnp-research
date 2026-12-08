# Public release provenance

The research campaign was completed before publication preparation. The private research repository remains the master copy of that campaign. This repository is a separate clone. Its history was then rewritten with `git filter-repo` to remove local usernames, a hostname, a GPU device identifier, a filesystem device name, and absolute home-directory paths.

That rewrite did not change mathematical conclusions or the original experimental JSON. It did change commit identifiers. A commit in this repository is a new object. It does not retain the cryptographic identity of the corresponding private commit.

Raw files in `results/raw/` still contain the `git_commit` string written when the campaign ran. That string names a private commit. It will not resolve in this repository. The map below is the link.

CPU count, installed memory, operating system, compiler, Python and Lean versions, dependency versions, resource limits, and the GPU model name were kept. The GPU was not used.

## Private commit to public commit

| Private research commit | Public commit | What the commit recorded |
|---|---|---|
| `ae05a2de49b8d786e94fc05359b233bec984c93b` | `6e273fd8bff5fef35ade269b04627a7fb79ea2b7` | Workspace and campaign code |
| `5ec26e633262a62cdbc81b6b622c5c826de19977` | `d240618db943d46d75ec50939424c3019a10dc7f` | Campaign results |
| `1d87602880de28538deaa02d16d451ce2a120ecd` | `f28c3a37c16ff567e65a3feccda9ffbd29ccdbe5` | Phase 2 Lean verifier |
| `9a7b9d1b075a1ff78af7f35aced2eaa61f6895e5` | `093e105b1078f419886869ee94eb80054d75c73f` | Phase 3 structural review |
| `690909866eb052b53234d22d967e6608770a12e2` | `b5c64716e05b5a7021ca6fe72394e46fa61ac618` | Phase 3B feasibility |
| `72533050aefe05460e0e8cce1e6a49959d4aae8d` | `f657fb1a86cf01f59abe98849e50a7bb39e2f369` | Closeout |
| `b948e682ac9e07b27882ef70525f2955acd43e3c` | `5d9648566f05431b038a07606a16fe6fac8b75e0` | Claims-ledger heading |
| `b4df695f544168f519d299da793929236515b873` | `501569708645759352429af7f82f37467b6b31e7` | Publication preparation |

The same map is stored outside both repositories, in the private release audit, so it does not depend on this file remaining unchanged.

A later commit in this public repository adds release notes, license files, non-destructive reproduction output, and this provenance record. That commit has no private predecessor. Its hash is the tip of this repository after that commit.

Author and committer email addresses were not rewritten. Two authenticated GitHub accounts exist, and the noreply address was not selected. See `FINAL_PUBLIC_RELEASE_REPORT.md`.
