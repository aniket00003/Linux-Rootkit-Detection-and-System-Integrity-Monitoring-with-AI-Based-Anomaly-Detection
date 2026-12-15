# From observation to report

Keep measured records and synthetic cases labelled at every step. An unavailable check must remain visible in the final report.

```mermaid
flowchart TD
    A["Authorized guest"] --> C["Origin, build, scope and time"]
    B["Labelled offline test set"] --> C
    C --> D["M01 Processes"]
    C --> E["M02 Syscalls"]
    C --> F["M03 Binaries"]
    C --> G["M04 Modules"]
    R["Scoped references"] --> H["Compare and explain"]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I["SQLite history"]
    I --> J["CLI report with coverage"]
    I -.-> K["Optional web dashboard"]
```

**A useful report can be incomplete**

If three checks complete and the fourth lacks an approved measurement, report 3 of 4 completed. Preserve the missing check and explain the gap.

Design source — sections 05 and 07. The optional dashboard reads the same results.
