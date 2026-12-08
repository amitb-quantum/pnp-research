# Final public release report

Date of this check: 2026-12-07. The private research master was not modified. No remote was configured. Nothing was pushed. Phase 4 was not started. P versus NP remains unresolved. No novel mathematical contribution is claimed.

## Conclusion

**READY FOR PUBLIC RELEASE**

Publication still requires a separate authorization before anyone creates the GitHub repository, configures a remote, pushes, or publishes the release.

## Noreply verification

The principal investigator approved `213222756+amitb-quantum@users.noreply.github.com`.

The public GitHub API for `amitb-quantum` returns numeric id `213222756` and creation date `2025-05-24`. That date is after 18 July 2017, so GitHub's published noreply form is `ID+username@users.noreply.github.com`. The approved string matches that form and the account id.

Remaining limitation: the authenticated token does not have the `user` scope, so GitHub's email API did not return the noreply address as a stored account email. The match is the published formula plus the public account id, confirmed by the principal investigator's explicit approval. The account `amitb-quantum` is authenticated. The repository address is `https://github.com/amitb-quantum/pnp-research`. No public release date is assigned. This candidate has not been pushed.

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

## Editorial corrections after clearance

Present-tense claims that a logarithmic strong unit-propagation backdoor plus a polynomial-time finder implies P = NP now state the missing condition: the family must be NP-hard, and a restricted promise class alone does not establish the conclusion. The wording matches the counting already recorded for Hemaspaandra and Narváez, Theorems 3.5 and 3.6 in the inspected arXiv HTML. No new theorem was added.

The NP definition in the README now states polynomially bounded certificate length, deterministic polynomial-time verification, soundness for no-instances, and completeness for yes-instances. The H003 figures 7, 6, 7, 7, 6, 7, 7, 7 are named as primal graph treewidths, matching `results/raw/E004.json` and `proofs/counterexamples/H003_treewidth.md`. The H002 paragraph quotes the preregistered statement and falsification rule and separates incompleteness of unit propagation from computational hardness. The `inputBits` sentence now follows `encLits` in `Cost.lean`: `binDigits` of each index plus a sign bit. The Lean file was not edited.

The enumeration off the promise is no longer described as rejecting every satisfiable formula that lacks a small strong unit-propagation backdoor. A weak backdoor or one successful branch may still return a model. The Dilkina examples show that the promise can fail. They do not show universal rejection.

The certificate definitions support one further elementary consequence, and it is included as such. A polynomial-time many-one reduction from unrestricted SAT that preserves the promise, yes-instances into the yes set and no-instances into the no set, would put SAT in coNP and therefore yield NP = coNP, in addition to the already recorded quasipolynomial consequence. No such reduction is claimed, and the observation is not presented as a new theorem.

The replacement executive-summary paragraph was identified only by its opening and closing phrases. The full paragraph was not present in the correction instructions, so the existing executive summary was left unchanged rather than rewritten from those endpoints.

Release-status sentences that said the GitHub repository had not been created were replaced by the repository address, with the closeout date kept distinct from an unassigned public release date. No DOI was added.

## README

Relative links are rechecked with this correction commit. The opening states that P versus NP is unresolved and that no novel mathematical contribution is claimed.

## Repository name availability

The repository address recorded in `CITATION.cff` is `https://github.com/amitb-quantum/pnp-research`. It has no DOI and no public release date. The research closeout date remains 2026-12-07.

## Licenses

MIT for original code. CC BY 4.0 for original documentation and the artifacts named in `LICENSING.md`. Mathlib, third-party packages, and cited papers are not relicensed.

## Remaining publication blockers

None inside this candidate. The only remaining step is explicit authorization to create the public repository, push this history, and publish tag `v1.0.0-research-closeout`.
