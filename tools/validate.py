import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json, collections, datetime
L = json.load(open(os.path.join(ROOT,'catalog','resources.json'), encoding='utf-8'))
C = {f['properties']['name'] for f in json.load(open(os.path.join(ROOT,'site','counties.geojson'), encoding='utf-8'))['features']}
E = dict(cat='gov stats geo histmap library archive museum science law language edu transport history nature culture civic intl list'.split(),
         type='portal api dataset collection forum wiki site database service list model'.split(),
         access='open free-view registration on-request paid'.split(), status='live unverified stale dead'.split(),
         cov='national international county city point'.split())
AGENT_API = 'rest ckan oai-pmh ogc sparql graphql iiif gtfs feed other'.split()
AGENT_AUTH = 'none key oauth registration'.split()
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
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', x.get('checked') or '') or x['checked'] > datetime.date.today().isoformat(): err.append(f'{x["id"]}: checked')
    if 'agent' in x:
        ag = x['agent']
        if not isinstance(ag, dict) or not ag: err.append(f'{x["id"]}: agent not an object'); continue
        extra = set(ag) - {'api', 'endpoint', 'auth', 'bulk', 'mcp', 'note'}
        if extra: err.append(f'{x["id"]}: agent unknown keys {sorted(extra)}')
        if 'api' in ag and ag['api'] not in AGENT_API: err.append(f'{x["id"]}: bad agent.api={ag["api"]}')
        if ag.get('auth') not in AGENT_AUTH: err.append(f'{x["id"]}: bad agent.auth={ag.get("auth")}')
        if 'bulk' in ag and not isinstance(ag['bulk'], bool): err.append(f'{x["id"]}: agent.bulk not bool')
        if 'endpoint' in ag and not str(ag['endpoint']).startswith('http'): err.append(f'{x["id"]}: agent.endpoint')
        if 'note' in ag and not isinstance(ag['note'], str): err.append(f'{x["id"]}: agent.note')
        if not (ag.get('api') or ag.get('bulk') or ag.get('mcp')): err.append(f'{x["id"]}: agent has no api, bulk or mcp')
        for m in ag.get('mcp', []):
            if isinstance(m, dict) and not isinstance(m.get('generic', False), bool): err.append(f'{x["id"]}: agent.mcp generic must be bool')
            if not (isinstance(m, dict) and m.get('name') and str(m.get('url', '')).startswith('http')): err.append(f'{x["id"]}: bad agent.mcp item')
print('entries', len(L)); A = [x['agent'] for x in L if 'agent' in x]; print('agent', len(A), 'bulk', sum(1 for a in A if a.get('bulk')), 'mcp', sum(1 for a in A if a.get('mcp')), 'api', dict(collections.Counter(a.get('api', '-') for a in A).most_common())); print('errors', len(err)); print('\n'.join(err[:50]))
for k in ('cat', 'cov', 'status', 'type', 'access'):
    print(k, dict(collections.Counter(x[k] for x in L).most_common()))
