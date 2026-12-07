"""Find where Chinese terms first appear in the translation (to anchor notes).

Usage: python3 -I find_terms.py <work> 升华者 疫变 "泰坦" [--all]
Prints segment id + context for the first occurrence of each term
(or every occurrence with --all), skipping tags.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import chunk_names, parse_segments  # noqa: E402

work = sys.argv[1]
terms = [t for t in sys.argv[2:] if t != '--all']
show_all = '--all' in sys.argv
segs = []
for c in chunk_names(work):
    p = os.path.join(work, 'out', c + '.txt')
    if os.path.exists(p):
        segs.extend((c, sid, re.sub(r'<[^>]+>', '', s)) for sid, s in parse_segments(p))
for term in terms:
    hits = 0
    for c, sid, t in segs:
        k = t.find(term)
        if k >= 0:
            print(f'{term}  {c} {sid}: …{t[max(0, k - 50):k + len(term) + 50]}…')
            hits += 1
            if not show_all:
                break
    if not hits:
        print(f'{term}: not found')
