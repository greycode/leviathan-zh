"""Write one sub-agent task per chunk, plus a per-chunk term table.

Usage:
    python3 -I make_prompts.py --config config/book2.json --work <work> [--repo <repo-root>]

Writes:
    <work>/prompts/chunkNNN.md   the full task text to hand to one sub-agent
    <work>/terms/chunkNNN.md     glossary rows (from config glossary.filtered files)
                                 whose English source occurs in this chunk
The core glossary (config glossary.core) is read whole by every agent.
"""
import argparse
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import chunk_names, load_json, parse_segments, read, write  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--config', required=True)
ap.add_argument('--work', required=True)
ap.add_argument('--repo', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
args = ap.parse_args()
cfg = load_json(args.config)
repo, work = os.path.abspath(args.repo), os.path.abspath(args.work)
gcfg = cfg.get('glossary', {})
core = gcfg.get('core', 'glossary/glossary.md')
filtered = gcfg.get('filtered', [])
extra_by_group = cfg.get('chunk_extra', {})
template = read(os.path.join(repo, 'prompts', 'subagent-prompt.md'))
manifest = {m['chunk'][:-4]: m['name'] for m in load_json(os.path.join(work, 'manifest.json'))}


def table_rows(path):
    """Yield (variants, row_text) for each data row of every markdown table."""
    for line in read(path).splitlines():
        if not line.startswith('|') or re.match(r'^\|[\s|:-]+\|?$', line):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 2 or cells[0] in ('原文', 'source'):
            continue
        src = re.sub(r'（[^）]*）|\([^)]*\)', '', cells[0])
        variants = [v.strip() for v in src.split('/') if v.strip() and not re.search(r'[一-鿿]', v)]
        if variants:
            yield variants, line


rows = []
for f in filtered:
    p = os.path.join(repo, f)
    if os.path.exists(p):
        rows.extend(table_rows(p))

names = chunk_names(work)
for k, name in enumerate(names):
    segs = parse_segments(os.path.join(work, 'chunks', name + '.txt'))
    text = html.unescape(re.sub(r'<[^>]+>', ' ', '\n'.join(s for _, s in segs)))
    hits = []
    for variants, line in rows:
        for v in variants:
            if re.search(r'(?<![A-Za-z])' + re.escape(v) + r'(?![A-Za-z])', text, re.I):
                hits.append(line)
                break
    terms_note = ''
    if hits:
        write(os.path.join(work, 'terms', name + '.md'),
              '| 原文 | 译文 | 说明 |\n|---|---|---|\n' + '\n'.join(dict.fromkeys(hits)) + '\n')
        terms_note = f'另外读 {work}/terms/{name}.md：本块出现的、前几册已定下的译名，必须沿用。'
    prev_name = names[k - 1] if k > 0 else None
    next_name = names[k + 1] if k + 1 < len(names) else None
    nb = []
    if prev_name:
        if os.path.exists(os.path.join(work, 'out', prev_name + '.txt')):
            nb.append(f'{work}/out/{prev_name}.txt 的最后几段（已译文本，便于衔接）')
        else:
            nb.append(f'{work}/chunks/{prev_name}.txt 的最后几段')
    if next_name:
        nb.append(f'{work}/chunks/{next_name}.txt 的前几段')
    neighbor = ('如需判断代词或指代，可只读 ' + '、'.join(nb) + '（只作参考，不要翻译）。') if nb else ''
    group = manifest.get(name, '')
    extra = extra_by_group.get(group, '')
    prompt = (template.replace('{NAME}', name).replace('{WORK}', work).replace('{REPO}', repo)
              .replace('{CORE}', os.path.join(repo, core)).replace('{TERMS}', terms_note)
              .replace('{NEIGHBOR}', neighbor).replace('{EXTRA}', ('\n' + extra + '\n') if extra else ''))
    write(os.path.join(work, 'prompts', name + '.md'), prompt)
    print(f'{name}: {len(hits)} known terms')
print(f'wrote {len(names)} prompts to {work}/prompts/')
