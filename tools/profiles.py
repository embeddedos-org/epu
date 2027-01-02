"""Validate proposed EPU profiles and show logical tile counts."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = [(32,128,256), (64,256,384), (128,512,768), (256,1024,1536)]
FIELDS = {"id", "tier", "revision", "status", "cores"}
TILES = dict(cpu=4, rt=4, dsp=4, ai=8)
REVISION = "R0.1"
STATUS = "proposed"

def validate(data, name, tier, total):
    if not isinstance(data, dict):
        raise ValueError(f"{name} is not a JSON object")
    if data.get("id") != name or data.get("tier") != tier:
        raise ValueError(f"{name} identity or tier mismatch")
    if data.get("revision") != REVISION or data.get("status") != STATUS:
        raise ValueError(f"{name} must be {STATUS!r} at revision {REVISION}")
    cores = data.get("cores")
    if not isinstance(cores, dict) or cores.keys() != TILES.keys():
        raise ValueError(f"{name} invalid core classes")
    unknown = sorted(data.keys() - FIELDS)
    if unknown:
        raise ValueError(f"{name} unknown fields {unknown}")
    for key, size in TILES.items():
        count = cores[key]
        if type(count) is not int or count <= 0 or count % size:
            raise ValueError(f"{name} invalid {key} tile allocation: {count!r} is not a positive multiple of {size}")
    if sum(cores.values()) != total:
        raise ValueError(f"{name} expected {total} cores, found {sum(cores.values())}")
    return {key: cores[key] // size for key, size in TILES.items()}

def unique_keys(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError(f"duplicate key in {[key for key, _ in pairs]}")
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", nargs="?")
    args = parser.parse_args()
    expected = {}
    failures = []
    for gen, row in enumerate(ROADMAP, 1):
        for tier, total in zip(("Core","Pro","Max"), row):
            name = f"g{gen}-{total}"
            expected[ROOT / "configs" / f"gen{gen}" / f"{name}.json"] = (name,tier,total)
    found = set((ROOT / "configs").rglob("*.json"))
    problems = [f"{label} {path.relative_to(ROOT).as_posix()}"
                for label, paths in (("missing", set(expected) - found), ("unexpected", found - set(expected)))
                for path in sorted(paths)]
    if problems:
        parser.error(", ".join(problems))
    if args.profile and args.profile not in [p.stem for p in expected]:
        parser.error(f"unknown profile {args.profile!r}; choose from {', '.join(p.stem for p in expected)}")
    for path, (name,tier,total) in expected.items():
        try:
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
            tiles = validate(data,name,tier,total)
        except ValueError as error:  # includes JSON and UTF-8 decoding errors
            failures.append(f"{path.relative_to(ROOT).as_posix()}: {error}")
            continue
        if not args.profile or args.profile == name:
            print(name, tier, total, "cores | tiles", tiles)
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")
    print(f"Validated {len(expected)} profiles")

if __name__ == "__main__":
    main()
