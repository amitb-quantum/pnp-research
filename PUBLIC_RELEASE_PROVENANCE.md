# Public release provenance

The research campaign was completed before publication preparation. The private research repository remains the master copy of that campaign. This repository is a separate clone. Its history was then rewritten with `git filter-repo` to remove local usernames, a hostname, a GPU device identifier, a filesystem device name, and absolute home-directory paths.

That rewrite did not change mathematical conclusions or the original experimental JSON. It did change commit identifiers. A commit in this repository is a new object. It does not retain the cryptographic identity of the corresponding private commit.

Raw files in `results/raw/` still contain the `git_commit` string written when the campaign ran. That string names a private commit. It will not resolve in this repository. The map below is the link.

CPU count, installed memory, operating system, compiler, Python and Lean versions, dependency versions, resource limits, and the GPU model name were kept. The GPU was not used.

## Private commit to public commit

| Private research commit | Public commit | What the commit recorded |
|---|---|---|
| `ae05a2de49b8d786e94fc05359b233bec984c93b` | `ac44d6b9e3cee36348ace8cf3ac4969552b6c01e` | Workspace and campaign code |
| `5ec26e633262a62cdbc81b6b622c5c826de19977` | `82563db422c5c25dad718c379c38811961608114` | Campaign results |
| `1d87602880de28538deaa02d16d451ce2a120ecd` | `36a69961d2673fe954a137375fc9381147b2793c` | Phase 2 Lean verifier |
| `9a7b9d1b075a1ff78af7f35aced2eaa61f6895e5` | `75640a5395f68a48b39575c96d2dc0993cfabe40` | Phase 3 structural review |
| `690909866eb052b53234d22d967e6608770a12e2` | `b0d7e853ad0219a7cc5d5365c13481d9bdf21b16` | Phase 3B feasibility |
| `72533050aefe05460e0e8cce1e6a49959d4aae8d` | `50f1e03004c99a1abf96cb79f22201e76c615274` | Closeout |
| `b948e682ac9e07b27882ef70525f2955acd43e3c` | `7422a68f6ae96e7068166ac473c0cdef9094576b` | Claims-ledger heading |
| `b4df695f544168f519d299da793929236515b873` | `d9a1ea36894612dff0f6dcb2c398767bd4bf707c` | Publication preparation |

The same map is stored outside both repositories, in the private release audit, so it does not depend on this file remaining unchanged.

A second rewrite replaced the author and committer email on every commit with `213222756+amitb-quantum@users.noreply.github.com`. That rewrite changed the public hashes again. The table above is the map after both rewrites. The name on every commit is Amit Brahmbhatt.

`bf395de4b9bf9a8e20a67561c5aea306ae87bbd0` is the public commit that adds licenses, non-destructive reproduction output, and the first provenance record. It has no private predecessor. The clearance commit that selects the GitHub account is its child and is the tip of this repository. Neither of those two commits is one of the eight private research commits.

Raw `git_commit` strings were not edited. They still name the private objects in the left column.
