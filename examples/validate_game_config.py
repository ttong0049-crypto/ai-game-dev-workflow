"""Validate a data-driven game configuration file.

Checks the failure modes that AI-generated config tables hit most often:
duplicate IDs, broken cross-references, and negative or missing numeric
fields. Standard library only, so it runs anywhere Python 3.10+ runs.

Usage:
    python validate_game_config.py sample_config.json
    python validate_game_config.py sample_config.json --strict

Exit code 0 means the config is clean, 1 means errors were found.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Collections whose entries are identified by an "id" field.
COLLECTIONS = ("items", "enemies", "skills", "levels")

# Numeric fields that must never be negative when present.
NON_NEGATIVE_FIELDS = (
    "hp", "attack", "defense", "speed", "price", "cost",
    "damage", "cooldown", "drop_rate", "exp",
)

# (collection, field, target_collection): every value in `field`
# (a single id or a list of ids) must exist in `target_collection`.
REFERENCES = (
    ("enemies", "drops", "items"),
    ("enemies", "skills", "skills"),
    ("levels", "enemies", "enemies"),
    ("levels", "reward_items", "items"),
)


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError("top level of the config must be a JSON object")
    return data


def index_ids(config: dict, errors: list[str]) -> dict[str, set[str]]:
    """Return {collection: {ids}} and record duplicate/missing ids."""
    index: dict[str, set[str]] = {}
    for name in COLLECTIONS:
        entries = config.get(name, [])
        if not isinstance(entries, list):
            errors.append(f"{name}: expected a list, got {type(entries).__name__}")
            index[name] = set()
            continue
        seen: set[str] = set()
        for pos, entry in enumerate(entries):
            if not isinstance(entry, dict):
                errors.append(f"{name}[{pos}]: expected an object")
                continue
            entry_id = entry.get("id")
            if not entry_id:
                errors.append(f"{name}[{pos}]: missing 'id'")
                continue
            if entry_id in seen:
                errors.append(f"{name}: duplicate id '{entry_id}'")
            seen.add(entry_id)
        index[name] = seen
    return index


def check_numeric_fields(config: dict, errors: list[str], warnings: list[str]) -> None:
    for name in COLLECTIONS:
        for entry in config.get(name, []) or []:
            if not isinstance(entry, dict):
                continue
            label = f"{name}/{entry.get('id', '?')}"
            for field in NON_NEGATIVE_FIELDS:
                if field not in entry:
                    continue
                value = entry[field]
                if not isinstance(value, (int, float)) or isinstance(value, bool):
                    errors.append(f"{label}: '{field}' must be a number, got {value!r}")
                elif value < 0:
                    errors.append(f"{label}: '{field}' must not be negative, got {value}")
            if name == "enemies" and "hp" in entry and entry["hp"] == 0:
                warnings.append(f"{label}: hp is 0, the enemy spawns dead")


def check_references(config: dict, index: dict[str, set[str]], errors: list[str]) -> None:
    for collection, field, target in REFERENCES:
        for entry in config.get(collection, []) or []:
            if not isinstance(entry, dict) or field not in entry:
                continue
            label = f"{collection}/{entry.get('id', '?')}"
            raw = entry[field]
            refs = raw if isinstance(raw, list) else [raw]
            for ref in refs:
                if ref not in index.get(target, set()):
                    errors.append(
                        f"{label}: '{field}' references unknown {target} id '{ref}'"
                    )


def validate(config: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    index = index_ids(config, errors)
    check_numeric_fields(config, errors, warnings)
    check_references(config, index, errors)
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("config", type=Path, help="path to the JSON config file")
    parser.add_argument("--strict", action="store_true",
                        help="treat warnings as errors")
    args = parser.parse_args(argv)

    try:
        config = load_config(args.config)
    except (OSError, ValueError) as exc:
        print(f"ERROR: cannot read {args.config}: {exc}")
        return 1

    errors, warnings = validate(config)
    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    total = sum(len(config.get(name, []) or []) for name in COLLECTIONS)
    if errors or (args.strict and warnings):
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s) "
              f"across {total} entries")
        return 1
    print(f"OK: {total} entries validated, 0 errors, {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
