# Final public release report

Date of this check: 2026-12-07. The private research master was not modified. No remote was configured. Nothing was pushed. Phase 4 was not started. P versus NP remains unresolved. No novel mathematical contribution is claimed.

## Conclusion

**READY FOR PUBLIC RELEASE**

Publication still requires a separate authorization before anyone creates the GitHub repository, configures a remote, pushes, or publishes the release.

## Noreply verification

The principal investigator approved `213222756+amitb-quantum@users.noreply.github.com`.

The public GitHub API for `amitb-quantum` returns numeric id `213222756` and creation date `2025-05-24`. That date is after 18 July 2017, so GitHub's published noreply form is `ID+username@users.noreply.github.com`. The approved string matches that form and the account id.

Remaining limitation: the authenticated token does not have the `user` scope, so GitHub's email API did not return the noreply address as a stored account email. The match is the published formula plus the public account id, confirmed by the principal investigator's explicit approval. The account `amitb-quantum` is authenticated. Queried as that account, `amitb-quantum/pnp-research` returns HTTP 404. The name is available. The repository was not created.

## Final public candidate HEAD

The tip is the commit that adds this revision of the report, on `master`, parent `bf395de4b9bf9a8e20a67561c5aea306ae87bbd0`. The full tip hash is written after the commit to the private audit file `public-candidate-head.txt`. A local tag `v1.0.0-research-closeout` is then applied to that tip. The tag is not pushed.

## Private master integrity

Path: `~/projects/pnp-research`.

HEAD is `b4df695f544168f519d299da793929236515b873`. The working tree is clean. There is no remote. History was not rewritten.

## Sanitized author and committer identity

Every commit in the public history has:

- Author and committer name: Amit Brahmbhatt
- Author and committer email: `213222756+amitb-quantum@users.noreply.github.com`

That email is set in the public repository's local Git configuration only. The global Git email was not changed.

The email rewrite changed public commit identifiers again. `PUBLIC_RELEASE_PROVENANCE.md` is the map after both rewrites. Those public objects do not keep the cryptographic identity of the private commits.

## Historical privacy audit

Searches of every public commit found no remaining personal email, no `/home/manager`, no hostname `vermithor`, no `user=manager`, no filesystem device path, and no GPU UUID. The only author and committer email is the approved noreply address. There is no remote and no branch other than `master`. The local closeout tag is created after this commit and is not pushed.

No credentials, private keys, or paper PDFs are tracked.

## Evidence checksum verification

All 8 files in `results/raw/` match the private repository by SHA-256. `results/processed/campaign_summary.json` matches as well. Their `git_commit` fields still store the private commit ids from the original run. Those strings are evidence. They are not objects in this repository. Manifests were not regenerated.

## Regression test results

`PYTHONPATH` pointed at this candidate's `src`. `python -m pytest` reported `28 passed in 0.26s`. That is the original 25 tests plus three tests that a reproduction does not overwrite `results/raw/`.

## Lean verification results

`bash scripts/verify_proofs.sh` completed the build. The axiom file did not change. `verify_iff_satisfies` and `verifyWork_quadratic` depend on `propext` and `Quot.sound`. The Lean sources contain no `sorry` and no `admit`. Claim C020 remains unresolved. The quadratic theorem remains a source-level operation count.

## README

About 6,460 words. Relative links resolve. The opening states that P versus NP is unresolved and that no novel mathematical contribution is claimed.

## Repository name availability

`https://github.com/amitb-quantum/pnp-research` is not an existing repository for the authenticated `amitb-quantum` account. `CITATION.cff` records that intended URL. It has no DOI and no public release date. The research closeout date remains 2026-12-07.

## Licenses

MIT for original code. CC BY 4.0 for original documentation and the artifacts named in `LICENSING.md`. Mathlib, third-party packages, and cited papers are not relicensed.

## Remaining publication blockers

None inside this candidate. The only remaining step is explicit authorization to create the public repository, push this history, and publish tag `v1.0.0-research-closeout`.
