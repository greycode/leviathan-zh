"""Check a translated chunk against its source.

Usage: python3 -I check_chunk.py <work_dir> <chunkNNN>

Checks: same segment ids in the same order, one line per segment, identical
tag sequence, Chinese text present, not too much English left.
Segment ids listed in <work>/allow_english.txt (one per line) are allowed to
stay in English (CIP data, URLs, invented scripts...).
Exit code 0 when clean.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import parse_segments, read  # noqa: E402

work, name = sys.argv[1], sys.argv[2]
allow_path = os.path.join(work, 'allow_english.txt')
allow = set(read(allow_path).split()) if os.path.exists(allow_path) else set()


def tags(s):
    return re.findall(r'<[^>]+>', s)


src = parse_segments(os.path.join(work, 'chunks', name + '.txt'))
out_path = os.path.join(work, 'out', name + '.txt')
if not os.path.exists(out_path):
    print('MISSING output file', out_path)
    sys.exit(1)
out = parse_segments(out_path)
problems = []
sids, oids = [s[0] for s in src], [o[0] for o in out]
if sids != oids:
    missing = [x for x in sids if x not in oids]
    extra = [x for x in oids if x not in sids]
    problems.append(f'segment ids differ: missing={missing[:10]} extra={extra[:10]} (src {len(sids)} / out {len(oids)})')
od = dict(out)
for sid, s in src:
    o = od.get(sid)
    if o is None:
        continue
    if '\n' in o:
        problems.append(f'{sid}: translation spans several lines; keep each segment on one line')
    if tags(s) != tags(o):
        problems.append(f'{sid}: tag sequence differs\n   src: {tags(s)}\n   out: {tags(o)}')
    if sid in allow:
        continue
    vis = re.sub(r'<[^>]+>', '', o)
    if re.search(r'[A-Za-z]{3,}', re.sub(r'<[^>]+>', '', s)) and not re.search(r'[一-鿿]', vis):
        problems.append(f'{sid}: no Chinese text in translation (if it must stay English, add the id to allow_english.txt)')
    eng = re.findall(r"[A-Za-z][A-Za-z'’]{3,}", vis)
    if len(eng) > 6:
        problems.append(f'{sid}: many English words left: {eng[:8]}')
if problems:
    print('\n'.join(problems))
    sys.exit(1)
print(f'OK {name}: {len(src)} segments')
