# What does RootGuard check?

Four questions guide the team. Each needs its own evidence, a decision rule and a clear statement of what remains unknown.

```mermaid
mindmap
  root((RootGuard))
    M01 Process visibility
      Identity and timing
      Comparable observations
    M02 Syscall evidence
      Exact build
      Approved reference
    M03 Binary checksums
      File digest
      Version and permissions
    M04 Kernel modules
      Expected inventory
      Provenance and policy
```

**What can the team claim?**

A difference is a reason to investigate. The report must show which checks ran, which evidence was simulated and what each observation can support.

Scope source — registered requirements R01–R04 and team extension R05.
