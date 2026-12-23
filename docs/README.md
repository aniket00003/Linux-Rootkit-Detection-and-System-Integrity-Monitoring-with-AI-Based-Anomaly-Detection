# RootGuard · Linux integrity monitoring

The current Python command-line monitor compares selected file contents with a saved SHA-256 baseline. The wider design includes four defensive checks. The integrated detector and its target-OS tests are still in development.

**[23 December 2026 · M04 compares loaded kernel modules](daily/2026-12-23.md)**

The M04 feature branch flags new and missing module names. The [M04 decision flow](visuals/09-m04-inventory.md) shows when the checker stops because the two inventories cannot be compared. Testing on both target systems is pending.

**[16 December 2026 · Five file checks and one important limitation](daily/2026-12-16.md)**

Changing a file's bytes produced an alert. Changing only its permissions left the digest unchanged. The [prototype result flow](visuals/08-prototype-results.md) explains each observation.

## Project map and decision flows

- [What does RootGuard check?](visuals/01-scope.md)
- [From observation to report](visuals/02-architecture.md)
- [Why is a process missing?](visuals/03-processes.md)
- [Can we check the syscall table?](visuals/04-syscalls.md)
- [Has a critical file changed?](visuals/05-binaries.md)
- [Is a kernel module expected?](visuals/06-modules.md)
- [How the GitHub log should work](visuals/07-daily-updates.md)
- [What does the code detect today?](visuals/08-prototype-results.md)
- [When does M04 flag a module change?](visuals/09-m04-inventory.md)

Diagrams 1–6 cover the design. Diagram 7 explains the publishing process. Diagram 8 records a local exercise with the existing file monitor. Diagram 9 follows the M04 code on its feature branch. Each file contains editable Mermaid source and a short explanation.

## What is implemented?

| Area | Current evidence | Next step |
|---|---|---|
| M01 · Process views | Design | Verify timing and identity with benign examples |
| M02 · Syscall integrity | Build-dependent design | Confirm the permitted measurement for each guest |
| M03 · File integrity | Content comparison tested locally on Debian 13 | Test metadata separately and confirm both target guests |
| M04 · Kernel modules | Name comparison on `feature/m04-module-integrity` | Record T12–T15 on both target systems |
| Overall evaluation | 18 acceptance cases specified | Record outcomes on CentOS Stream 10 and Ubuntu 24.04 LTS |

The prototype cannot establish whether a machine contains a rootkit. No AI detection or cross-distribution performance result has been demonstrated.

## Technical documentation

- [Evidence flow and result format](05_ARCHITECTURE.md)
- [Four detection methods](06_DETECTION_METHODS.md)
- [Acceptance tests](10_TESTING.md)
- [Technical references](15_REFERENCES.md)
- [Run record template](templates/RUN.md)
- [Daily update template](templates/DAILY.md)

## Progress log

- [23 December 2026 · M04 inventory checks and test coverage](daily/2026-12-23.md)
- [16 December 2026 · Baseline, change, restoration, permissions and missing file](daily/2026-12-16.md)

Keep each entry tied to a source commit or verified test. Refer to contributors by role. Keep credentials, identifying information, raw host details and private discussions outside this public folder.
