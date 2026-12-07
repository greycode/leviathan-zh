"""Find and (optionally) replace known variant translations across all outputs.

variants.json maps a wrong/obsolete rendering to the canonical one:
    {"邮站": "驿站", "瞬击者": "瞬动者"}
Keys starting with "_" are comments and ignored.

Usage:
    python3 -I consistency.py <work> glossary/variants.json          # report only
    python3 -I consistency.py <work> glossary/variants.json --apply  # rewrite out/*.txt
After --apply, re-run status.py: replacements never touch tags, but check anyway.
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_json, read, write  # noqa: E402

work, vpath = sys.argv[1], sys.argv[2]
apply = '--apply' in sys.argv
variants = {k: v for k, v in load_json(vpath).items() if not k.startswith('_')}
total = 0
for f in sorted(glob.glob(os.path.join(work, 'out', 'chunk*.txt'))):
    s = read(f)
    o = s
    for bad, good in variants.items():
        n = s.count(bad)
        if n:
            print(f'{os.path.basename(f)}: {bad} -> {good} x{n}')
            total += n
            s = s.replace(bad, good)
    if apply and s != o:
        write(f, s)
print(f'{total} occurrence(s)' + (' replaced' if apply else ' found (use --apply to replace)'))
