# Is a kernel module expected?

Compare the inventory against the approved profile for this VM and build. A module can be legitimate even when it appears for the first time.

```mermaid
flowchart TD
    A["Review loaded module records"] --> B{"Is there a matching profile?"}
    B -->|No| F["Unknown - Record the profile gap"]
    B -->|Yes| C{"Is the inventory different?"}
    C -->|No| G["Inventory match - Check trust separately"]
    C -->|Yes| D{"Is there an approved reason?"}
    D -->|No| H["Review - Request supporting evidence"]
    D -->|Yes| E["Explain the new module"]
```

**Keep signature evidence separate**

A signer field alone does not establish validity or approval. If confirmation is unavailable, label the validation check UNKNOWN even when the inventory matches.

Cases T12–T15 · Sources S07–S09 and S18. An inventory and a signature check have separate outcomes.
