"""Reconcile two scoped lists of exact identifiers without merging similar names."""

import argparse
from collections import Counter
import json
from pathlib import Path


def read_list(path):
    counts = Counter()
    with path.open(encoding="utf-8-sig") as source:
        for line in source:
            key = line.strip()
            if key:
                counts[key] += 1
    if not counts:
        raise ValueError(f"{path} contains no keys. Check the source and extraction.")
    return counts


def describe(counts):
    return {
        "rows": sum(counts.values()),
        "unique": len(counts),
        "duplicates": {key: n for key, n in sorted(counts.items()) if n > 1},
    }


def compare(left, right):
    a, b = set(left), set(right)
    return {
        "left": describe(left),
        "right": describe(right),
        "common_count": len(a & b),
        "only_left": sorted(a - b),
        "only_right": sorted(b - a),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Compare two UTF-8 lists, one key per line, no header. "
        "Ignore blank lines and outer whitespace. Preserve case and punctuation."
    )
    parser.add_argument("left", type=Path, help="current catalogue")
    parser.add_argument("right", type=Path, help="accounted entries or earlier catalogue")
    args = parser.parse_args()
    try:
        result = compare(read_list(args.left), read_list(args.right))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
