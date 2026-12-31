"""Trace downstream systems that receive data from a given source. Report one shortest sharing path per recipient, even when the inventory contains cycles."""
import argparse
import json
import sys
from pathlib import Path
from collections import defaultdict, deque


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    edges = defaultdict(set)
    for src, dst in data["flows"]:
        edges[src].add(dst)
    root = data["start"]
    paths, queue = {root: [root]}, deque([root])
    while queue:
        node = queue.popleft()
        for child in sorted(edges[node]):
            if child not in paths:
                paths[child] = paths[node] + [child]
                queue.append(child)
    del paths[root]
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
