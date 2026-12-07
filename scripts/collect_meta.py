"""Gather what the sub-agents reported in <work>/meta/*.json.

Usage:
    python3 -I collect_meta.py <work> summaries   > summaries.md
    python3 -I collect_meta.py <work> terms       > new-terms.md
    python3 -I collect_meta.py <work> candidates  > note-candidates.md

terms: one glossary-style table row per new English source, first-seen order.
Sources translated differently by different chunks are listed first under
"需要裁定", so you can pick one and add it to variants.json / the glossary.
"""
import collections
import glob
import json
import os
import sys

work, what = sys.argv[1], sys.argv[2]
metas = []
for f in sorted(glob.glob(os.path.join(work, 'meta', 'chunk*.json'))):
    try:
        metas.append((os.path.basename(f)[:-5], json.load(open(f, encoding='utf-8'))))
    except Exception as e:  # noqa: BLE001
        print(f'<!-- unreadable {f}: {e} -->')
names = {}
mpath = os.path.join(work, 'manifest.json')
if os.path.exists(mpath):
    names = {m['chunk'][:-4]: m['name'] for m in json.load(open(mpath, encoding='utf-8'))}

if what == 'summaries':
    for c, m in metas:
        print(f"### {c}（{names.get(c, '')}）\n\n{m.get('summary', '').strip()}\n")
elif what == 'terms':
    seen = collections.OrderedDict()
    for c, m in metas:
        for t in m.get('new_terms', []):
            src = (t.get('source') or '').strip()
            if src:
                seen.setdefault(src, []).append(((t.get('target') or '').strip(), c, (t.get('note') or '').strip()))
    conflicts = {k: v for k, v in seen.items() if len({x[0] for x in v}) > 1}
    if conflicts:
        print('## 需要裁定（不同分块译法不同）\n\n| 原文 | 各分块译法 |\n|---|---|')
        for k, v in conflicts.items():
            alts = '；'.join(f'{t}（{c}）' for t, c, _ in v)
            print(f'| {k} | {alts} |')
        print()
    print('## 新增译名\n\n| 原文 | 译文 | 说明 |\n|---|---|---|')
    for k, v in seen.items():
        tgt = v[0][0] if k not in conflicts else '【待裁定】' + ' / '.join(dict.fromkeys(x[0] for x in v))
        note = next((x[2] for x in v if x[2]), '')
        print(f'| {k} | {tgt} | {note}（首见 {v[0][1]}） |')
elif what == 'candidates':
    for c, m in metas:
        for a in m.get('annotation_candidates', []):
            print(f"- {c} {a.get('segment')} **{a.get('term_zh')}**（{a.get('term_en')}）：{a.get('why', '')}\n"
                  f"  草稿：{a.get('note_draft', '')}")
else:
    raise SystemExit('what = summaries | terms | candidates')
