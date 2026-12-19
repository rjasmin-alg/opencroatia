import json, collections
L = json.load(open('/home/rjasmin/projects/opencroatia/data/resources.json', encoding='utf-8'))
C = {f['properties']['name'] for f in json.load(open('/home/rjasmin/projects/opencroatia/site/counties.geojson', encoding='utf-8'))['features']}
E = dict(cat='gov stats geo histmap library archive museum science law language edu transport history nature culture civic intl list'.split(),
         type='portal api dataset collection forum wiki site database service list model'.split(),
         access='open free-view registration on-request paid'.split(), status='live unverified stale dead'.split(),
         cov='national international county city point'.split())
err = []
ids = collections.Counter(x['id'] for x in L)
err += [f'dup id {k} x{v}' for k, v in ids.items() if v > 1]
import re
for x in L:
    for k in ['id', 'name', 'url', 'cat', 'type', 'desc', 'access', 'status', 'cov']:
        if not x.get(k): err.append(f'{x.get("id")}: missing {k}')
    for k, vals in E.items():
        if x.get(k) not in vals: err.append(f'{x["id"]}: bad {k}={x.get(k)}')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', x['id']): err.append(f'bad slug {x["id"]}')
    if not x['url'].startswith('http'): err.append(f'{x["id"]}: url')
    for l in x.get('links', []):
        if not l['url'].startswith('http'): err.append(f'{x["id"]}: link url')
    if x['cov'] == 'county':
        if not x.get('counties'): err.append(f'{x["id"]}: no counties')
        for c in x.get('counties', []):
            if c not in C: err.append(f'{x["id"]}: bad county {c}')
    elif 'counties' in x: err.append(f'{x["id"]}: counties on non-county')
    if x['cov'] in ('city', 'point'):
        if not (x.get('place') and isinstance(x.get('lat'), float) and isinstance(x.get('lon'), float)): err.append(f'{x["id"]}: geo missing')
        elif not (42.3 <= x['lat'] <= 46.6 and 13.4 <= x['lon'] <= 19.5): err.append(f'{x["id"]}: out of HR bbox')
    elif any(k in x for k in ('place', 'lat', 'lon')): err.append(f'{x["id"]}: geo on non-geo cov')
    if x.get('checked') != '2026-12-19': err.append(f'{x["id"]}: checked')
print('entries', len(L)); print('errors', len(err)); print('\n'.join(err[:50]))
for k in ('cat', 'cov', 'status', 'type', 'access'):
    print(k, dict(collections.Counter(x[k] for x in L).most_common()))
