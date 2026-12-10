#!/usr/bin/env python3
"""Record or verify SHA-256 hashes of experiment files inside a pre-registration markdown file.
  record: python prereg_hash.py record PREREG_x.md src/exp.py src/engine.py
  verify: python prereg_hash.py verify PREREG_x.md   (exit code 1 if any file changed)"""
import hashlib, re, sys
from pathlib import Path
TAG = "<!-- prereg-hashes -->"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("record", "verify"): sys.exit(__doc__)
    mode, doc = sys.argv[1], Path(sys.argv[2]); text = doc.read_text()
    if mode == "record":
        files = sys.argv[3:]
        if not files: sys.exit("give the files to hash")
        if TAG in text: sys.exit("hashes already recorded; write a new registration instead of overwriting")
        lines = "\n".join(f"- `{f}`: {sha(f)}" for f in files)
        doc.write_text(text.rstrip() + f"\n\n{TAG}\n{lines}\n"); print(lines); return
    if TAG not in text: sys.exit("no recorded hashes in " + str(doc))
    block = text.split(TAG, 1)[1]; bad = 0
    for f, h in re.findall(r"- `([^`]+)`: ([0-9a-f]{64})", block):
        ok = Path(f).exists() and sha(f) == h; bad += not ok
        print(("OK      " if ok else "CHANGED ") + f)
    if bad: print("The registered code changed: this run does not count as the registered test."); sys.exit(1)
    print("All hashes match.")
if __name__ == "__main__": main()
