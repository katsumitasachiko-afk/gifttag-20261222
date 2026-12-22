#!/usr/bin/env python3
"""
gifttag-20261222 - Entry for "The Strangest Gift Tag Under the Christmas Tree"
Writes a single fictional Christmas gift tag to $MAKEFUN_OUTPUT_DIR/entry.txt
"""

import os
import sys


def main() -> int:
    # Deterministic entry - no randomness, no network, no time dependence
    entry = 'To Dad, from the chainsaw he "tuned" in 2007: The chain seeks his thumb at 65 mph when he reaches for the tree.\n'

    # Validate length constraint: 1-120 chars inclusive of LF, target 90-117
    length = len(entry)
    if not (1 <= length <= 120):
        print(f"ERROR: Entry length {length} outside gate [1, 120]", file=sys.stderr)
        return 1
    if not (90 <= length <= 117):
        print(f"WARNING: Entry length {length} outside target [90, 117]", file=sys.stderr)

    # Validate single line (exactly one LF at end)
    if entry.count('\n') != 1 or not entry.endswith('\n'):
        print("ERROR: Entry must be exactly one line ending with LF", file=sys.stderr)
        return 1

    # Validate format: "To <named person>, from <named giver/object>:" + one sentence
    if not entry.startswith('To '):
        print("ERROR: Entry must start with 'To '", file=sys.stderr)
        return 1
    if ': ' not in entry:
        print("ERROR: Entry must contain ': ' separator", file=sys.stderr)
        return 1

    # Output directory
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    output_path = os.path.join(output_dir, 'entry.txt')

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Write entry
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(entry)

    print(f"Written {length} chars to {output_path}")
    return 0


if __name__ == '__main__':
    sys.exit(main())