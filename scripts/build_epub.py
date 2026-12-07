"""Assemble the Chinese EPUB: templates + translated chunks + notes + CSS + images.

Usage:
    python3 -I build_epub.py --config config/book1.json --src <unpacked-epub> \
        --work <work> --out <book.epub> [--css assets/zh_reading.css] \
        [--notes assets/annotations/book1.json] [--images <work>/images_zh]

The original EPUB is copied as is; only text, lang attributes, titles,
navigation labels, metadata, one extra stylesheet, notes and the listed
images change. Run EPUBCheck on the result afterwards.
"""
import argparse
import datetime
import html
import os
import re
import shutil
import sys
import tempfile
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import chunk_names, cn_num, find_opf, load_json, parse_segments, read, read_opf, write  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument('--config', required=True)
ap.add_argument('--src', required=True)
ap.add_argument('--work', required=True)
ap.add_argument('--out', required=True)
ap.add_argument('--css', default=os.path.join(REPO, 'assets', 'zh_reading.css'))
ap.add_argument('--notes', default=None, help='annotations json (default: config build.notes)')
ap.add_argument('--images', default=None, help='dir of replacement images (default: <work>/images_zh)')
ap.add_argument('--build-dir', default=None)
args = ap.parse_args()

cfg = load_json(args.config)
B = cfg['build']
TITLE = B['title_zh']
LANG = B.get('language', 'zh-CN')
PARTS = B.get('parts', {})
LABELS = B.get('labels', {})
build = args.build_dir or tempfile.mkdtemp(prefix='epub_build_')
if os.path.exists(build):
    shutil.rmtree(build)
shutil.copytree(args.src, build)
opf_path = find_opf(build)
opf_dir = os.path.dirname(opf_path)
opf, items, spine = read_opf(opf_path)


def label(text):
    t = text.strip()
    m = re.fullmatch(r'Chapter (\d+)', t, re.I)
    if m:
        return f'第{cn_num(int(m.group(1)))}章'
    m = re.fullmatch(r'Part ([IVXLC]+)\b.*', t, re.I)
    if m and m.group(1).upper() in PARTS:
        a, b = PARTS[m.group(1).upper()]
        return f'{a}　{b}'
    return LABELS.get(t, t)


# ---------- translations ----------
trans, order = {}, []
for c in chunk_names(args.work):
    p = os.path.join(args.work, 'out', c + '.txt')
    for sid, _ in parse_segments(os.path.join(args.work, 'chunks', c + '.txt')):
        order.append(sid)
    if os.path.exists(p):
        trans.update(dict(parse_segments(p)))
pos = {s: i for i, s in enumerate(order)}

# ---------- notes ----------
notes_path = args.notes or (os.path.join(REPO, B['notes']) if B.get('notes') else None)
notes = load_json(notes_path) if notes_path and os.path.exists(notes_path) else []
notes.sort(key=lambda a: pos[a['segment']])
notes_by_doc = {}
for n, a in enumerate(notes, 1):
    a['n'] = n
    seg = trans[a['segment']]
    start = 0
    while True:
        idx = seg.find(a['anchor'], start)
        if idx < 0 or seg.rfind('<', 0, idx) <= seg.rfind('>', 0, idx):
            break
        start = idx + 1
    if idx < 0:
        raise SystemExit(f"note anchor not found: {a['segment']} {a['anchor']}")
    end = idx + len(a['anchor'])
    m = re.match(r'(</(?:i|span|a|b|em|strong)>)+', seg[end:])
    if m:
        end += m.end()
    ref = f'<a class="noteref" epub:type="noteref" href="#zhnote{n}" id="zhnoteref{n}">{n}</a>'
    trans[a['segment']] = seg[:end] + ref + seg[end:]
    notes_by_doc.setdefault(a['segment'].rsplit('-', 1)[0], []).append(a)


def esc(t):
    return html.escape(t, quote=False)


def aside(a):
    term = f'<span class="fn-term">{esc(a["term"])}</span>' if a.get('term') else ''
    return (f'\t\t<aside class="footnote" epub:type="footnote" id="zhnote{a["n"]}" role="doc-footnote">'
            f'<p class="fn">{term}{esc(a["note"])}</p></aside>\n')


# ---------- content documents ----------
css_abs = os.path.join(opf_dir, 'css', 'zh_reading.css')
heading = B.get('chapter_heading', {})
h_pat = re.compile(heading.get('pattern',
                   r'(<h2 class="para-cn[^"]*"[^>]*>(?:<span[^>]*/>)?)\s*(?:CHAPTER|Chapter)\s+(\d+)\s*(</h2>)'))
h_fmt = heading.get('format', '第{cn}章')
orig_title = B.get('original_title', '')
missing = []
for idref, it in items.items():
    if 'xhtml' not in it.get('media-type', '') or 'nav' in it.get('properties', ''):
        continue
    href = it['href']
    path = os.path.join(opf_dir, href)
    tpl = os.path.join(args.work, 'templates', href)
    s = read(tpl if os.path.exists(tpl) else path)

    def sub(m):
        sid = m.group(1)
        if sid not in trans:
            missing.append(sid)
            return '{{MISSING:' + sid + '}}'
        return trans[sid]
    s = re.sub(r'\{\{SEG:([^}]+)\}\}', sub, s)
    s = h_pat.sub(lambda m: m.group(1) + h_fmt.format(cn=cn_num(int(m.group(2))), n=m.group(2)) + m.group(3), s)
    s = re.sub(r'((?:xml:)?lang)="en(?:-[A-Za-z]{2})?"', lambda m: f'{m.group(1)}="{LANG}"', s)

    def tsub(m):
        t = m.group(1)
        suffix = f', {orig_title}'
        if orig_title and t.endswith(suffix):
            return f'<title>{label(t[:-len(suffix)])} · {TITLE}</title>'
        return f'<title>{TITLE if t == orig_title else label(t)}</title>'
    s = re.sub(r'<title>([^<]*)</title>', tsub, s)
    if 'zh_reading.css' not in s:
        rel = os.path.relpath(css_abs, os.path.dirname(path)).replace(os.sep, '/')
        s = s.replace('</head>', f'\t<link href="{rel}" rel="stylesheet" type="text/css"/>\n\t</head>', 1)
    for old, new in B.get('alt_replace', {}).items():
        s = s.replace(old, new)
    for rn, (a1, b1) in PARTS.items():
        s = re.sub(r'alt="' + rn + r' [^"]*"', f'alt="{a1} {b1}"', s, flags=re.I)
    base = os.path.basename(href)
    for old, new in B.get('replace_by_file', {}).get(base, {}).items():
        s = s.replace(old, new)
    if base == B.get('toc_file'):
        s = re.sub(r'(<a href="[^"]+">)([^<]+)(</a>)', lambda m: m.group(1) + label(m.group(2)) + m.group(3), s)
        s = re.sub(r'<h1>([^<]+)</h1>', lambda m: f'<h1>{label(m.group(1))}</h1>', s)
    if idref in notes_by_doc:
        block = ''.join(aside(a) for a in notes_by_doc[idref])
        s = re.sub(r'(\s*)</body>', lambda m: '\n' + block + m.group(1) + '</body>', s, count=1)
    write(path, s)
if missing:
    print(f'WARNING: {len(missing)} segments untranslated, e.g. {missing[:10]}')

# ---------- nav / ncx ----------
for it in items.values():
    p = os.path.join(opf_dir, it['href'])
    if 'nav' in it.get('properties', ''):
        s = read(p)
        s = re.sub(r'(<a href="[^"]+"(?: epub:type="[^"]+")?>)([^<]+)(</a>)', lambda m: m.group(1) + label(m.group(2)) + m.group(3), s)
        s = re.sub(r'<h1>([^<]+)</h1>', lambda m: f'<h1>{label(m.group(1))}</h1>', s)
        s = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', s)
        s = re.sub(r'((?:xml:)?lang)="en(?:-[A-Za-z]{2})?"', lambda m: f'{m.group(1)}="{LANG}"', s)
        write(p, s)
    elif it.get('media-type') == 'application/x-dtbncx+xml':
        s = read(p)
        s = re.sub(r'<text>([^<]+)</text>', lambda m: f'<text>{TITLE if m.group(1).strip() == orig_title else label(m.group(1))}</text>', s)
        s = re.sub(r'xml:lang="en(?:-[A-Za-z]{2})?"', f'xml:lang="{LANG}"', s)
        write(p, s)

# ---------- OPF ----------
m = re.search(r'<dc:title(?: id="([^"]+)")?[^>]*>[^<]*</dc:title>', opf)
if m:
    tid = m.group(1)
    opf = opf.replace(m.group(0), re.sub(r'>[^<]*<', f'>{TITLE}<', m.group(0)), 1)
    if tid:
        opf = re.sub(r'(<(?:opf:)?meta refines="#' + tid + r'" property="file-as">)[^<]*(</(?:opf:)?meta>)', r'\g<1>' + TITLE + r'\g<2>', opf)
if B.get('description_zh'):
    opf = re.sub(r'<dc:description>.*?</dc:description>', f'<dc:description>{esc(B["description_zh"])}</dc:description>', opf, flags=re.S)
if B.get('creator_original') and B.get('creator_zh'):
    opf = re.sub(r'(<dc:creator[^>]*>)' + re.escape(B['creator_original']) + r'(</dc:creator>)', r'\g<1>' + B['creator_zh'] + r'\g<2>', opf)
opf = re.sub(r'<dc:language>[^<]*</dc:language>', f'<dc:language>{LANG}</dc:language>', opf)
opf = re.sub(r'xml:lang="en(?:-[A-Za-z]{2})?"', f'xml:lang="{LANG}"', opf)
if 'zh_reading.css' not in opf:
    rel = os.path.relpath(css_abs, opf_dir).replace(os.sep, '/')
    opf = opf.replace('</manifest>', f'  <item href="{rel}" id="zhcss" media-type="text/css"/>\n  </manifest>', 1)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
opf = re.sub(r'<meta property="dcterms:modified">[^<]*</meta>', f'<meta property="dcterms:modified">{now}</meta>', opf)
write(opf_path, opf)

# ---------- assets ----------
os.makedirs(os.path.dirname(css_abs), exist_ok=True)
shutil.copy(args.css, css_abs)
img_dir = args.images or os.path.join(args.work, 'images_zh')
by_base = {os.path.basename(it['href']): it['href'] for it in items.values() if it.get('media-type', '').startswith('image/')}
if os.path.isdir(img_dir):
    for fn in sorted(os.listdir(img_dir)):
        if fn in by_base:
            shutil.copy(os.path.join(img_dir, fn), os.path.join(opf_dir, by_base[fn]))
        else:
            print(f'WARNING: image {fn} is not in the manifest, skipped')

# ---------- zip ----------
if os.path.exists(args.out):
    os.remove(args.out)
with zipfile.ZipFile(args.out, 'w') as z:
    z.write(os.path.join(build, 'mimetype'), 'mimetype', compress_type=zipfile.ZIP_STORED)
    for root, dirs, files in os.walk(build):
        dirs.sort()
        for f in sorted(files):
            full = os.path.join(root, f)
            rel = os.path.relpath(full, build)
            if rel != 'mimetype':
                z.write(full, rel, compress_type=zipfile.ZIP_DEFLATED)
print(f'built {args.out}: {os.path.getsize(args.out)} bytes, {len(notes)} notes, {len(missing)} missing segments')
