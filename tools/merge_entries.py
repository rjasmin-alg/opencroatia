"""Merge new entries (JSONL files) into catalog/resources.json.

Usage: python3 -I tools/merge_entries.py new1.jsonl [new2.jsonl ...]

Skips an entry whose id, or whose normalised url, is already in the catalogue
(or earlier in the input), and reports what it skipped. Run tools/validate.py after.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = os.path.join(ROOT, 'catalog', 'resources.json')


def norm(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://(www\.)?', '', u)
    return u.rstrip('/')


rows = json.load(open(CAT, encoding='utf-8'))
ids = {r['id'] for r in rows}
urls = {norm(r['url']): r['id'] for r in rows}
added, skipped = [], []
for path in sys.argv[1:]:
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip().rstrip(',')
        if not line or line in '[]':
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            skipped.append(f'{path}:{n}: bad JSON ({e})')
            continue
        if r.get('id') in ids:
            skipped.append(f'{r.get("id")}: id exists')
            continue
        if norm(r.get('url')) in urls:
            skipped.append(f'{r.get("id")}: url already in {urls[norm(r.get("url"))]}')
            continue
        rows.append(r)
        ids.add(r['id'])
        urls[norm(r['url'])] = r['id']
        added.append(r['id'])

with open(CAT, 'w', encoding='utf-8') as f:
    f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n]\n')
print(f'added {len(added)}, skipped {len(skipped)}, total {len(rows)}')
for s in skipped:
    print('  skip', s)
