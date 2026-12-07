"""Dump an unpacked EPUB's text in reading order (for glossary research).

Usage: python3 -I extract_text.py <unpacked-epub> <out.txt>
Each spine document starts with '##### <href>'; section breaks become '* * *'.
Grep it for names, count capitalised words, read openings of chapters, etc.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import find_opf, read, read_opf  # noqa: E402

src, out = sys.argv[1], sys.argv[2]
opf = find_opf(src)
_, items, spine = read_opf(opf)
lines = []
for idref in spine:
    it = items.get(idref)
    if not it or 'xhtml' not in it.get('media-type', ''):
        continue
    s = read(os.path.join(os.path.dirname(opf), it['href']))
    body = s[s.find('<body'):]
    lines.append(f"\n##### {it['href']}")
    for m in re.finditer(r'<(p|h1|h2|h3|li)\b[^>]*>(.*?)</\1>|<hr\b[^>]*>', body, re.S):
        if m.group(0).startswith('<hr'):
            lines.append('* * *')
            continue
        t = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        if t:
            lines.append(t)
with open(out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')
print(f'{out}: {sum(len(x.split()) for x in lines)} words')
