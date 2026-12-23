# When does M04 flag a module change?

The `check` command reads the saved baseline and the names Linux currently lists in `/proc/modules`. M04 checks three details against the baseline for the virtual machine (VM) — the profile ID, kernel release and architecture.

```mermaid
flowchart TD
    A["Saved baseline"] --> C{"Inputs usable?"}
    B["Live module list"] --> C
    C -->|No| X["INCONCLUSIVE · 2"]
    C -->|Yes| D{"Same VM setup?"}
    D -->|No| X
    D -->|Yes| E{"Same set of names?"}
    E -->|Yes| M["MATCH · 0"]
    E -->|No| R["REVIEW · 1"]
    R --> L["List added and missing names"]
    classDef match fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef review fill:#fef3c7,stroke:#b45309,color:#78350f
    classDef unknown fill:#e0e7ff,stroke:#4338ca,color:#312e81
    class M match
    class R review
    class X unknown
```

*Figure 9. M04 checks whether the two lists can be compared before it looks for changes. The numbers are exit codes.*

## Why the first decision matters

If Linux denies access to the live list, M04 cannot tell which modules are loaded. It returns `INCONCLUSIVE` instead of reporting every saved name as missing. A different kernel release also stops the comparison because an upgrade can change the expected drivers.

With comparable lists, even a routine device connection can add a name and trigger `REVIEW`. A reviewer checks the reason for the change. A `MATCH` only establishes that the visible names agree. Signature verification remains separate.

**Scope** · This diagram describes `module_integrity.py` at `5e20fa4adfaa` on `feature/m04-module-integrity`. The [wider M04 design](06-modules.md) includes a later review of approved changes. The [23 December progress note](../daily/2026-12-23.md) records the available test evidence.
