# How the GitHub log should work

A daily entry should tell a reviewer what changed, what was tested and which diagram explains it. This is the proposed workflow.

```mermaid
flowchart TD
    A["Read approved evidence"] --> B{"Meaningful new change?"}
    B -->|No| C["Skip duplicate or empty update"]
    B -->|Yes| D["Filter private data and link evidence"]
    D --> E{"Does a visual need to change?"}
    E -->|Yes| F["Edit the relevant diagram and explain why"]
    E -->|No| G["Link the existing diagram"]
    F --> H["Prepare dated note"]
    G --> H
    H --> I{"Authorized documentation branch available?"}
    I -->|No| J["Retain draft and report blocker"]
    I -->|Yes| K["Write and verify the documentation commit"]
```

**Publication requires a connected repository**

Keep the daily log separate from implementation work. If a write is blocked or its outcome is uncertain, retain the draft and verify the repository before retrying.

Documentation branch — docs/rootguard-progress. Keep student records, private discussions and raw host information out of all updates.
