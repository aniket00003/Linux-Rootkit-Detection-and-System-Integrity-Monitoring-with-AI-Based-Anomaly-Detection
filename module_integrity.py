#!/usr/bin/env python3
"""Compare loaded Linux kernel-module names with a protected profile baseline."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import re
import sys

MODULES_PATH = Path("/proc/modules")
SCHEMA_VERSION = 1
EXIT_MATCH = 0
EXIT_REVIEW = 1
EXIT_INCONCLUSIVE = 2
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.+-]+$")
PROFILE_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,64}$")


def validate_name(value, label):
    if not isinstance(value, str) or not NAME_PATTERN.fullmatch(value):
        raise ValueError(f"invalid {label}: {value!r}")
    return value


def validate_profile_id(value):
    if not PROFILE_PATTERN.fullmatch(value):
        raise ValueError(
            "profile ID must be 1-64 characters using letters, digits, '.', '_' or '-'"
        )
    return value


def read_loaded_modules(path=MODULES_PATH):
    """Read module names from the kernel's loaded-module inventory."""
    modules = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        fields = line.split()
        if len(fields) < 6:
            raise ValueError(f"malformed {path} entry on line {line_number}")
        modules.append(validate_name(fields[0], "module name"))
    if len(modules) != len(set(modules)):
        raise ValueError(f"duplicate module names found in {path}")
    return sorted(modules)


def parse_roles(role_specs, loaded_modules):
    roles = {}
    loaded = set(loaded_modules)
    for spec in role_specs:
        module, separator, description = spec.partition("=")
        validate_name(module, "role module")
        description = description.strip()
        if not separator or not description:
            raise ValueError(f"role must use MODULE=DESCRIPTION format: {spec!r}")
        if module not in loaded:
            raise ValueError(f"role module is not currently loaded: {module}")
        if module in roles:
            raise ValueError(f"duplicate role for module: {module}")
        roles[module] = description
    return dict(sorted(roles.items()))


def create_baseline(profile_id, role_specs):
    modules = read_loaded_modules()
    return {
        "schema_version": SCHEMA_VERSION,
        "profile_id": profile_id,
        "kernel_release": platform.release(),
        "architecture": platform.machine(),
        "source": str(MODULES_PATH),
        "captured_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "approved_modules": modules,
        "roles": parse_roles(role_specs, modules),
    }


def save_baseline(path, baseline):
    """Create a new private manifest; never replace an existing baseline."""
    payload = json.dumps(baseline, indent=2, sort_keys=True) + "\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
    except Exception:
        path.unlink(missing_ok=True)
        raise


def validate_baseline(baseline):
    if not isinstance(baseline, dict) or baseline.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported or invalid baseline format")
    for field in ("profile_id", "kernel_release", "architecture", "source", "captured_at_utc"):
        if not isinstance(baseline.get(field), str) or not baseline[field]:
            raise ValueError(f"baseline has an invalid {field}")
    validate_profile_id(baseline["profile_id"])
    if baseline["source"] != str(MODULES_PATH):
        raise ValueError("baseline source is not /proc/modules")

    modules = baseline.get("approved_modules")
    if not isinstance(modules, list):
        raise ValueError("baseline approved_modules must be a list")
    for module in modules:
        validate_name(module, "baseline module name")
    if modules != sorted(set(modules)):
        raise ValueError("baseline module names must be unique and sorted")

    roles = baseline.get("roles")
    if not isinstance(roles, dict):
        raise ValueError("baseline roles must be an object")
    for module, description in roles.items():
        validate_name(module, "baseline role module")
        if module not in modules or not isinstance(description, str) or not description.strip():
            raise ValueError(f"invalid role metadata for module: {module}")


def load_baseline(path):
    baseline = json.loads(path.read_text(encoding="utf-8"))
    validate_baseline(baseline)
    return baseline


def compare_inventory(baseline, current_modules, profile_id):
    context_differences = []
    if baseline["profile_id"] != profile_id:
        context_differences.append("profile ID differs from baseline")
    if baseline["kernel_release"] != platform.release():
        context_differences.append("kernel release differs from baseline")
    if baseline["architecture"] != platform.machine():
        context_differences.append("architecture differs from baseline")
    if context_differences:
        return {"status": "INCONCLUSIVE", "reasons": context_differences}

    approved = set(baseline["approved_modules"])
    observed = set(current_modules)
    unexpected = sorted(observed - approved)
    missing = sorted(approved - observed)
    return {
        "status": "REVIEW" if unexpected or missing else "MATCH",
        "unexpected": unexpected,
        "missing": missing,
    }


def print_report(baseline, result):
    print("M04 loaded-module inventory")
    print(f"Profile: {baseline['profile_id']}")
    print(f"Kernel: {platform.release()} ({platform.machine()})")
    print(f"Baseline captured: {baseline['captured_at_utc']}")
    print(f"Result: {result['status']}")
    if result["status"] == "INCONCLUSIVE":
        for reason in result["reasons"]:
            print(f"  - {reason}")
        print("No inventory comparison was made.")
    elif result["status"] == "MATCH":
        print("No loaded-module name differences were found.")
    else:
        print("Unexpected loaded modules (not in baseline):")
        for module in result["unexpected"]:
            print(f"  + {module}")
        if not result["unexpected"]:
            print("  none")
        print("Baseline modules currently missing:")
        for module in result["missing"]:
            print(f"  - {module}")
        if not result["missing"]:
            print("  none")
        print("Review each difference; legitimate system changes can cause alerts.")
    print("Signature verification: UNKNOWN (not performed)")
    print("Package provenance: NOT COLLECTED")
    print("A MATCH does not prove the kernel is rootkit-free.")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Compare loaded module names with a profile-specific baseline."
    )
    commands = parser.add_subparsers(dest="action", required=True)

    baseline = commands.add_parser("baseline", help="create a protected inventory baseline")
    baseline.add_argument("manifest", type=Path, help="new JSON manifest path")
    baseline.add_argument("--profile-id", required=True, help="stable ID for this VM/profile")
    baseline.add_argument(
        "--role",
        action="append",
        default=[],
        metavar="MODULE=DESCRIPTION",
        help="optional note for a currently loaded module; may be repeated",
    )

    check = commands.add_parser("check", help="compare the current inventory with a baseline")
    check.add_argument("manifest", type=Path, help="JSON manifest created by baseline")
    check.add_argument("--profile-id", required=True, help="same VM/profile ID used for baseline")
    return parser


def main():
    args = build_parser().parse_args()
    try:
        profile_id = validate_profile_id(args.profile_id)
        if args.action == "baseline":
            baseline = create_baseline(profile_id, args.role)
            save_baseline(args.manifest, baseline)
            print(
                f"Baseline saved: {args.manifest} "
                f"({len(baseline['approved_modules'])} loaded module names)"
            )
            print("Protect this file and create it only from a reviewed system state.")
            return EXIT_MATCH

        baseline = load_baseline(args.manifest)
        current_modules = read_loaded_modules()
        result = compare_inventory(baseline, current_modules, profile_id)
        print_report(baseline, result)
        return {
            "MATCH": EXIT_MATCH,
            "REVIEW": EXIT_REVIEW,
            "INCONCLUSIVE": EXIT_INCONCLUSIVE,
        }[result["status"]]
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as error:
        if args.action == "check":
            print(f"INCONCLUSIVE: check could not be completed: {error}", file=sys.stderr)
            return EXIT_INCONCLUSIVE
        print(f"ERROR: baseline was not created: {error}", file=sys.stderr)
        return EXIT_INCONCLUSIVE


if __name__ == "__main__":
    raise SystemExit(main())
