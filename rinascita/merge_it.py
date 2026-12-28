#!/usr/bin/env python3
"""Insert new Italian entries into values-it/strings.xml in base catalog order.

Usage: merge_it.py <base strings.xml> <it strings.xml> <new entries fragment.xml>
The existing catalog is kept byte for byte; new entries are inserted right after
the closest preceding base key that is already in the catalog.
"""
import bisect
import re
import sys
from pathlib import Path

ENTRY = re.compile(r'^[ \t]*<(string|plurals)\s+name="([^"]+)"(.*?)(?:/>|</\1>)[ \t]*$', re.S | re.M)
BASE = Path(sys.argv[1])
TARGET = Path(sys.argv[2])
FRAGMENT = Path(sys.argv[3])

base_order = [m.group(2) for m in ENTRY.finditer(BASE.read_text(encoding="utf-8"))]
base_pos = {name: i for i, name in enumerate(base_order)}


def line_starts(lines):
    starts, pos = [], 0
    for line in lines:
        starts.append(pos)
        pos += len(line)
    return starts


def line_of(starts, offset):
    return bisect.bisect_right(starts, offset) - 1


target_lines = TARGET.read_text(encoding="utf-8").splitlines(keepends=True)
joined = "".join(target_lines)
t_starts = line_starts(target_lines)

existing = {}
for m in ENTRY.finditer(joined):
    existing[m.group(2)] = (line_of(t_starts, m.start()), line_of(t_starts, m.end() - 1))
if not existing:
    raise SystemExit("no entries found in target catalog")

fragment_lines = FRAGMENT.read_text(encoding="utf-8").splitlines(keepends=True)
fragment = "".join(fragment_lines)
f_starts = line_starts(fragment_lines)
new_entries = {}
for m in ENTRY.finditer(fragment):
    new_entries[m.group(2)] = fragment_lines[line_of(f_starts, m.start()):line_of(f_starts, m.end() - 1) + 1]

new_names = []
for name in new_entries:
    if name in existing:
        continue
    if name not in base_pos:
        raise SystemExit(f"new key {name} is not in the base catalog")
    new_names.append(name)
new_names.sort(key=lambda n: base_pos[n])

existing_order = sorted(existing, key=lambda n: existing[n][0])
end_line = {end: name for name, (_, end) in existing.items()}
inserts = {}
first_line = existing[existing_order[0]][0]
for name in new_names:
    bp = base_pos[name]
    anchor = None
    for ex in existing_order:
        if base_pos[ex] < bp:
            anchor = ex
        else:
            break
    inserts.setdefault(anchor, []).append(name)

out = []
for i, line in enumerate(target_lines):
    if i == first_line and None in inserts:
        for name in inserts[None]:
            out.extend(new_entries[name])
    out.append(line)
    anchor = end_line.get(i)
    if anchor in inserts:
        for name in inserts[anchor]:
            out.extend(new_entries[name])

TARGET.write_text("".join(out), encoding="utf-8")
total = len(existing) + len(new_names)
print(f"inserted {len(new_names)} entries; catalog now has {total} entries")
