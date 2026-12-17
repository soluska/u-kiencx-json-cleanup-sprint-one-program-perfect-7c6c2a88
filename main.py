#!/usr/bin/env python3
"""Write one Node.js 22 program to /output/entry.txt.

The program reads a JSON array of objects from stdin, keeps the
first record for each id, sorts by numeric id ascending, and
writes the resulting JSON array to stdout. All fields preserved.
"""
import os

PROGRAM = """// Keep first record per id, sort by numeric id ascending.
const fs = require("fs");

// Read all of stdin at once (handles chunked input correctly).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index by id, first record wins.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

const result = [...firstById.values()];

// Compare without subtraction: a.id - b.id can lose precision
// for large safe integers, so compare directly instead.
result.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(result));
"""


def main() -> None:
    # Gate: the judged text must be 1..1000 UTF-8 characters.
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    assert PROGRAM.strip(), "entry text must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(PROGRAM)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(PROGRAM)


if __name__ == "__main__":
    main()
