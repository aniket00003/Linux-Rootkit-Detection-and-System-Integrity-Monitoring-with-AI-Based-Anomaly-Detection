# Linux file integrity monitor

A Python 3.11+ command-line tool for detecting changes to selected files. It saves a SHA-256 baseline and reports changed, missing, or unreadable files on subsequent checks.

## Try it on Linux

From the repository root, use a fresh temporary directory for the sample files.

```sh
demo=$(mktemp -d)
printf 'enabled=true\n' > "$demo/settings.conf"
python3 integrity.py baseline "$demo/baseline.json" "$demo/settings.conf"
python3 integrity.py check "$demo/baseline.json"
printf 'enabled=false\n' > "$demo/settings.conf"
python3 integrity.py check "$demo/baseline.json"
```

The first check prints **OK** and exits with code 0. The second prints **CHANGED** and exits with code 1. An authorized configuration update also triggers an alert. Review the change before creating a new trusted baseline. Keep the baseline protected separately from monitored files.

The prototype checks file contents. Rootkit identification and AI anomaly detection are outside its current scope.

## M04 loaded kernel modules

[The M04 checker](module_integrity.py) records the names of the modules Linux lists in `/proc/modules`. It compares that list with a saved baseline for one VM profile. Checks are read-only.

### Create a baseline and check it

Start on a VM whose current state you trust. Run these commands from the repository root with Python 3.11 or newer. Use a different profile ID and baseline file for each VM configuration.

```sh
mkdir -p -m 700 "$HOME/.local/state/rootguard"
manifest="$HOME/.local/state/rootguard/ubuntu-lab.json"
python3 module_integrity.py baseline "$manifest" --profile-id ubuntu-24.04-lab
python3 module_integrity.py check "$manifest" --profile-id ubuntu-24.04-lab
```

Run `baseline` once and repeat `check` whenever you want to compare the current inventory. The baseline file is private to its owner by default. Keep a trusted copy outside the VM. The tool refuses to overwrite an existing file.

To record what a module does, include `--role 'ext4=filesystem driver'` in the **initial** baseline command if `ext4` appears in `/proc/modules`. You can repeat `--role` for other loaded modules. These notes do not affect the comparison.

### Read the result

| Result | Exit code | Meaning |
| --- | --- | --- |
| `MATCH` | 0 | The same module names appear in both lists. |
| `REVIEW` | 1 | A new name appeared or a baseline module is missing. |
| `INCONCLUSIVE` | 2 | The profile ID, kernel release or architecture differs, or the tool could not read or validate the data. |

This version expects every baseline module to stay loaded. Connecting a device or starting a service can change the list. Investigate differences before accepting a new baseline. After a kernel upgrade, review the new state and use a new filename.

M04 compares names only. It cannot see built-in drivers or modules hidden from `/proc/modules`. It does not verify signatures, package origins, files on disk or code in memory. A match cannot rule out a rootkit.

Testing on Ubuntu 24.04 LTS and CentOS Stream 10 is pending.
