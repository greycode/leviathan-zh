"""Show which chunks are translated, pass the check and have a meta file.

Usage: python3 -I status.py <work_dir>
Prints one line per chunk and, at the end, the chunks that still need an
agent (no output, failing check, or no meta).
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import chunk_names  # noqa: E402

work = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
todo, no_meta = [], []
for c in chunk_names(work):
    has_out = os.path.exists(os.path.join(work, 'out', c + '.txt'))
    has_meta = os.path.exists(os.path.join(work, 'meta', c + '.json'))
    if has_out:
        r = subprocess.run([sys.executable, '-I', os.path.join(here, 'check_chunk.py'), work, c],
                           capture_output=True, text=True)
        ok = r.returncode == 0
        first = (r.stdout.strip().splitlines() or [''])[0][:70]
    else:
        ok, first = False, '-- not translated'
    print(f"{c}  {'M' if has_meta else '-'}  {'OK ' if ok else 'ERR'}  {first}")
    if not ok:
        todo.append(c)
    elif not has_meta:
        no_meta.append(c)
print()
print('need translation/fix:', ' '.join(todo) or '(none)')
print('missing meta only   :', ' '.join(no_meta) or '(none)')
