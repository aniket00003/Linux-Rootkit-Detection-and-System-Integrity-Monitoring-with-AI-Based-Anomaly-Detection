# Has a critical file changed?

A SHA-256 digest checks the file contents. Check ownership, permissions and the approved software version separately.

```mermaid
flowchart TD
    A["Select a monitored file"] --> B{"Is the reference trustworthy?"}
    B -->|No| F["Unknown - Establish provenance"]
    B -->|Yes| C{"Do bytes and metadata match?"}
    C -->|Yes| G["Match - Record checked properties"]
    C -->|No| D{"Is the change authorized?"}
    D -->|No| H["Review - Explain the changed field"]
    D -->|Yes| E["Explain the change"]
```

**Demonstrate it on a harmless copy**

Start with two disposable files and their fingerprints. Modify one copy and compare again. A missing reference must produce a different result from a changed file.

Cases T07–T11 · Sources S11–S13. This path assumes readable files. Report an unreadable file separately from confirmed absence.
