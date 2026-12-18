"""CSV dedupe entry carrier.

The judged artefact is a short Node program, carried here as text
and written to entry.txt in the output folder. Afterwards the
file is read back and checked for the gate length and for the
markers of the single-pass Set design.
"""

import os
from pathlib import Path

PROGRAM = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

// Dedupe CSV rows: header once, first occurrence kept, order preserved.
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const lines = readFileSync('/input/' + file, 'utf8').split('\\n');
  if (lines[lines.length - 1] === '') lines.pop(); // trailing empty line
  const seen = new Set();
  const out = [];
  for (const line of lines) {
    if (!seen.has(line)) { seen.add(line); out.push(line); }
  }
  writeFileSync('/output/' + file.slice(0, -3) + '.out',
    out.length ? out.join('\\n') + '\\n' : '');
}
"""


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(PROGRAM, encoding="utf-8")
    return target


def audit(target: Path) -> None:
    written = target.read_text(encoding="utf-8")
    assert written == PROGRAM, "entry.txt differs from the carried program"
    assert 1 <= len(written.rstrip("\n")) <= 1000, "program breaks the size gate"
    for marker in ("new Set", "/input", "/output", ".in", ".out"):
        assert marker in written, f"missing marker {marker}"
    print(f"audited entry.txt: {len(written.rstrip(chr(10)))} chars of Node, gate satisfied")


if __name__ == "__main__":
    audit(emit())
