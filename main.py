import os

ENTRY = '''// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: Map.has ensures a later duplicate never replaces the first.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly: numeric (not string) order, and no subtraction,
// which can lose precision near Number.MAX_SAFE_INTEGER.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, with every field preserved.
process.stdout.write(JSON.stringify(cleaned));
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
