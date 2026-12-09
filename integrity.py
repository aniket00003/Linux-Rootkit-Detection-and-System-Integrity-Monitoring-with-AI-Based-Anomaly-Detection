"""Compare explicitly selected files with a saved SHA-256 baseline."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    baseline = commands.add_parser("baseline")
    baseline.add_argument("manifest", type=Path)
    baseline.add_argument("files", nargs="+", type=Path)
    check = commands.add_parser("check")
    check.add_argument("manifest", type=Path)
    args = parser.parse_args()
    if args.action == "baseline":
        records = {str(p.resolve()): digest(p) for p in args.files}
        with args.manifest.open("x", encoding="utf-8") as stream:
            json.dump(records, stream, indent=2)
        return 0
    records = json.loads(args.manifest.read_text(encoding="utf-8"))
    changed = False
    for filename, expected in records.items():
        try:
            status = "OK" if digest(Path(filename)) == expected else "CHANGED"
        except OSError as error:
            status = type(error).__name__
        print(f"{status}  {filename}")
        changed |= status != "OK"
    return int(changed)


if __name__ == "__main__":
    raise SystemExit(main())
