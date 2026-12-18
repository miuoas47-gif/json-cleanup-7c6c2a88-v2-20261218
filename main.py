#!/usr/bin/env python3
"""Write the Node.js JSON cleanup program to /output/entry.txt.

The emitted program is the entry text: under the 1,000-character
gate, standard library only, and byte-for-byte deterministic.
"""

import os

PROGRAM = """\
const fs = require("node:fs");

// Read the whole JSON array from stdin. Input is always valid,
// ids are safe integers, and an empty array is allowed.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One linear pass: keep only the first record for each id.
// Later duplicates are dropped, even with different data.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by ascending numeric id: negatives and large safe
// integers order numerically, never as strings. Direct
// comparison avoids any subtraction overflow concern.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Write exactly the resulting JSON array, every field of
// each surviving record preserved, with no extra logging.
process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
