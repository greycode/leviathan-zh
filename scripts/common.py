"""Shared helpers for the translation pipeline (no third-party deps)."""
import json
import os
import re

SEG = re.compile(r'^<<<([^>]+)>>>\s*$', re.M)
CN_DIGITS = '零一二三四五六七八九'


def load_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def find_opf(root):
    """Return the absolute path of the OPF file of an unpacked EPUB."""
    container = read(os.path.join(root, 'META-INF', 'container.xml'))
    m = re.search(r'full-path="([^"]+)"', container)
    if not m:
        raise SystemExit('container.xml has no rootfile full-path')
    return os.path.join(root, m.group(1))


def read_opf(opf_path):
    """Return (opf_text, items_by_id, spine_idrefs). Items keep all attributes."""
    s = read(opf_path)
    items = {}
    for m in re.finditer(r'<item\b([^>]*?)/?>', s):
        attrs = dict(re.findall(r'([\w:.-]+)="([^"]*)"', m.group(1)))
        if 'id' in attrs:
            items[attrs['id']] = attrs
    spine = re.findall(r'<itemref\b[^>]*\bidref="([^"]+)"', s)
    return s, items, spine


def parse_segments(path):
    """Parse a chunk file (<<<id>>> + one line) into a list of (id, text)."""
    parts = SEG.split(read(path))
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]


def cn_num(n):
    """1 -> 一, 12 -> 十二, 42 -> 四十二 (1..99)."""
    if n < 10:
        return CN_DIGITS[n]
    if n < 20:
        return '十' + (CN_DIGITS[n - 10] if n > 10 else '')
    t, u = divmod(n, 10)
    return CN_DIGITS[t] + '十' + (CN_DIGITS[u] if u else '')


def chunk_names(work):
    d = os.path.join(work, 'chunks')
    return sorted(f[:-4] for f in os.listdir(d) if f.startswith('chunk') and f.endswith('.txt'))
