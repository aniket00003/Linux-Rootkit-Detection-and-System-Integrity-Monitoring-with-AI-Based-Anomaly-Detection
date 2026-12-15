# Why is a process missing?

Compare observations from the same boot and namespace. A short-lived process may have finished while the two lists were being collected.

```mermaid
flowchart TD
    A["Compare process records"] --> B{"Are the views comparable?"}
    B -->|No| F["Unknown - Check access and scope"]
    B -->|Yes| C{"Is a record missing?"}
    C -->|No| G["Match - The views agree"]
    C -->|Yes| D{"Does the difference persist?"}
    D -->|No| H["Reconcile - Check for a normal exit"]
    D -->|Yes| E["Review the discrepancy"]
```

**A normal exit can explain a difference**

If the exit is confirmed, record EXPLAINED. If the cause remains unclear, preserve the uncertainty. Both ps and direct procfs reads rely on procfs.

Cases T01–T04 · Sources S01–S03 and S14. A repeated discrepancy still needs investigation.
