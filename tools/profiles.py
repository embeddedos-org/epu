"""Validate proposed EPU profiles and show logical tile counts."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = [(32,128,256), (64,256,384), (128,512,768), (256,1024,1536)]
TILES = dict(cpu=4, rt=4, dsp=4, ai=8)

def validate(data, name, tier, total):
    if not isinstance(data, dict):
        raise ValueError(f"{name} is not a JSON object")
    if data.get("id") != name or data.get("tier") != tier:
        raise ValueError(f"{name} identity or tier mismatch")
    cores = data.get("cores")
    if not isinstance(cores, dict) or cores.keys() != TILES.keys():
        raise ValueError(f"{name} invalid core classes")
    for key, size in TILES.items():
        count = cores[key]
        if type(count) is not int or count <= 0 or count % size:
            raise ValueError(f"{name} invalid {key} tile allocation")
    if sum(cores.values()) != total:
        raise ValueError(f"{name} expected {total} cores")
    return {key: cores[key] // size for key, size in TILES.items()}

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
    diff = set((ROOT / "configs").rglob("*.json")) ^ set(expected)
    if diff:
        parser.error(f"missing or unexpected profiles {diff}")
    if args.profile and args.profile not in [p.stem for p in expected]:
        parser.error("unknown profile")
    for path, (name,tier,total) in expected.items():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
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
