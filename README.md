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
