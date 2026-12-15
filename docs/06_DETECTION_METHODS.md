# 06 · Four checks and their limits

## M01 · Process discrepancy

**Input.** Capture two time-stamped views in the same boot and PID namespace. The procfs view includes numeric process directories. The reported view can start with a process listing. Record the scope and observation quality for each. [S01–S03, S14]

**Decision.** Match process identities where possible using PID and start time. On differences, record which side is missing, repeat the observation and consider confirmed exits, new processes, PID reuse and permission failures. A persistent unexplained discrepancy goes to REVIEW. Mark incompatible scope UNKNOWN.

**Why this matters.** A short-lived process can terminate while a list is being read. A listing utility that reads procfs also shares a source with the direct read. Even full agreement offers limited evidence of a trustworthy kernel.

## M02 · System call table integrity

**Input.** For each target record the exact build, native ABI, documentation of dispatch behaviour, scope of the approved read-only address evidence, trusted reference and comparison rule. [S04–S06]

**Decision.** Determine whether the measured table is relevant to the claim. Check that the reference matches the build and address context. Where authorized comparable evidence exists, compare entries and the digest of their consistently ordered representation. Keep raw address data local. Report missing evidence, inapplicability or a comparison result explicitly.

**Demonstration.** Use two labelled, fictional maps, each containing the same service IDs and symbolic handler labels. Equal inputs in a different row order should match after sorting. Change one label in a second fixture and verify that the report identifies the differing entry. This exercises the comparison rule only. It leaves the live address-inspection requirement open.

**Limitation.** Even a correct table digest cannot certify all active dispatch paths. Raw addresses from different boots may differ legitimately. Never change protection settings for a demonstration.

## M03 · Critical binary checksums

**Input.** Choose a short allowlist of relevant utilities by resolved path, distribution, package and version. On a documented clean image, record a protected reference hash, owner and mode. Do not silently trust the first scan of an unknown machine. [S11–S13]

**Decision.** Read the file without changing it. Compare SHA-256 and metadata separately. Report missing monitored objects distinctly from missing baselines or unreadable paths. Check update approval before replacing any reference. A comparison invalidated by a file changing during collection should be retried or marked UNKNOWN.

**Existing prototype.** The repository already has a SHA-256 command-line monitor. A local run reported changes to the contents and identified a missing test copy. A change in permissions alone returned OK. The design below extends that behaviour. See the 16 December 2026 progress entry.

**Target guest demonstration.** Record hashes for two disposable files. Verify both, append one line to a copy, and confirm only the altered copy differs when checked against its corresponding reference. A metadata-only change must leave the content hash unchanged.

## M04 · Kernel module integrity

**Input.** Start with the observed inventory and an approved list for the kernel and VM device profile. For any difference, record expected role, corresponding package evidence, available signature metadata and relevant validation policy. [S07–S09, S18]

**Decision.** Check whether an approved driver or hardware change explains the difference. Record actual validation evidence separately from the presence of signer text. A known inventory difference without explanation merits REVIEW. An unavailable validation source is UNKNOWN for that subcheck.

**Limitation.** Built-in components and runtime patches fall outside a simple module inventory. A module file on disk may differ from what is resident. Two views of the same underlying list count as a single source.

## Combining evidence

For each module, include the observation, its provenance, the expected state, the reason for the decision and the easiest next review step. A missing check stays missing even when all other checks match. Keep real, historical and synthetic evidence separate.
