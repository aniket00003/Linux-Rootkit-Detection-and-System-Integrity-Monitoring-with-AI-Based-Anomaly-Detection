# Can we check the syscall table?

Start with the exact x86-64 kernel build. The presence of a table alone cannot establish how the running kernel dispatches system calls.

```mermaid
flowchart TD
    A["Identify the measurement"] --> B{"Is the table relevant here?"}
    B -->|No| F["Unsupported - Explain the build limit"]
    B -->|Yes| C{"Is matched evidence available?"}
    C -->|No| G["Unknown - Record the missing input"]
    C -->|Yes| D{"Do entries and digest match?"}
    D -->|No| H["Review - Identify the difference"]
    D -->|Yes| E["Match within this scope"]
```

**Take this question to the guide**

If live evidence is unavailable, agree on an acceptable demonstration. Label an offline comparison as simulated. It cannot close the live requirement by itself.

Cases T05–T06 and T16–T17 · Sources S05–S06. If applicability itself is uncertain, report UNKNOWN.
