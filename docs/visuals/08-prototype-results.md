# What does the code detect today?

Two sample files shared a baseline on Debian 13 with Python 3.12.16. File A stayed unchanged across five comparisons.

```mermaid
flowchart TD
    A["Baseline two equal files"] --> B["1. Original bytes - both OK"]
    B --> C["2. Edit B - CHANGED"]
    C --> D["3. Restore B - both OK"]
    D --> E["4. Change mode of B - both OK"]
    E --> F["5. Remove B - FileNotFoundError"]
```

**Why did the permission change pass?**

The existing script compares file contents. The permission bits are separate metadata. The proposed M03 design checks both. CentOS and Ubuntu validation is still pending.

Observed in integrity.py at fa9ccbc5bc76. Exit codes in order were 0, 1, 0, 0 and 1. See the 16 December 2026 progress record for the test setup.
