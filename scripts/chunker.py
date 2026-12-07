"""Split an unpacked EPUB into translatable segments and chunk files.

Every block element (<p>, <h1>-<h3>, <li>) that has visible text becomes one
segment. The page keeps a {{SEG:id}} placeholder in work/templates/, and the
segment's raw XHTML goes into work/chunks/chunkNNN.txt:

    <<<c001-0002>>>
    <p class="para-pf">...</p>

Usage:
    python3 -I chunker.py --config config/book1.json --src <unpacked-epub> --work <work-dir>
"""
import argparse
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import find_opf, load_json, read, read_opf, save_json, write  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--config', required=True)
ap.add_argument('--src', required=True, help='unpacked EPUB root (has META-INF/)')
ap.add_argument('--work', required=True)
args = ap.parse_args()

cfg = load_json(args.config).get('chunking', {})
SKIP = set(cfg.get('skip', []))
GROUPS = cfg.get('groups', {})          # e.g. {"front": [...], "back": [...]}
LEADING = cfg.get('leading_groups', ['front'])
TRAILING = cfg.get('trailing_groups', ['back'])
TARGET = cfg.get('target_bytes', 19000)
SPLIT_AT = cfg.get('split_threshold', 22000)
NEVER = cfg.get('never_translate_markers', ['release_identifier_line', 'class="identifier"'])

opf_path = find_opf(args.src)
opf_dir = os.path.dirname(opf_path)
_, items, spine = read_opf(opf_path)
BLOCK = re.compile(r'<(p|h1|h2|h3|li)(\s[^>]*)?>.*?</\1>', re.S)


def visible(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


segs_by_doc = {}
for idref in spine:
    item = items.get(idref)
    if not item or idref in SKIP or 'xhtml' not in item.get('media-type', ''):
        continue
    href = item['href']
    raw = read(os.path.join(opf_dir, href))
    start = raw.index('<body')
    segs = []

    def rep(m):
        block = m.group(0)
        txt = visible(block)
        if not txt or re.fullmatch(r'[|\s]+', txt):
            return block
        if any(marker in block for marker in NEVER):  # e.g. print-run ids
            return block
        sid = f'{idref}-{len(segs) + 1:04d}'
        segs.append({'id': sid, 'src': block})
        return '{{SEG:' + sid + '}}'

    body = BLOCK.sub(rep, raw[start:])
    write(os.path.join(args.work, 'templates', href), raw[:start] + body)
    if segs:
        segs_by_doc[idref] = {'href': href, 'segs': segs}

grouped = {i for ids in GROUPS.values() for i in ids}
chunks = []  # (name, segs)


def group_chunk(name):
    sl = []
    for i in GROUPS.get(name, []):
        if i in segs_by_doc:
            sl.extend(segs_by_doc[i]['segs'])
    if sl:
        chunks.append((name, sl))


for g in LEADING:
    group_chunk(g)
for idref, info in segs_by_doc.items():
    if idref in grouped:
        continue
    segs = info['segs']
    total = sum(len(s['src']) for s in segs)
    n = max(1, round(total / TARGET + 0.25)) if total > SPLIT_AT else 1
    per, cur, acc, part = total / n, [], 0, 1
    for s in segs:
        cur.append(s)
        acc += len(s['src'])
        if acc >= per * part and part < n:
            chunks.append((f'{idref}_{part}', cur))
            cur, part = [], part + 1
    if cur:
        chunks.append((f'{idref}_{part}' if n > 1 else idref, cur))
for g in TRAILING:
    group_chunk(g)

manifest = []
for k, (name, segs) in enumerate(chunks, 1):
    fn = f'chunk{k:03d}.txt'
    write(os.path.join(args.work, 'chunks', fn), ''.join(f"<<<{s['id']}>>>\n{s['src']}\n" for s in segs))
    manifest.append({'chunk': fn, 'name': name, 'n_segs': len(segs),
                     'bytes': sum(len(s['src']) for s in segs)})
save_json(os.path.join(args.work, 'manifest.json'), manifest)
save_json(os.path.join(args.work, 'segments.json'), segs_by_doc)
print(f'{len(manifest)} chunks, {sum(m["n_segs"] for m in manifest)} segments')
for m in manifest:
    print(f"  {m['chunk']}  {m['name']:<40} {m['n_segs']:>4} segs {m['bytes']:>7} bytes")
