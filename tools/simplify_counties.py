"""Simplify geoBoundaries HRV ADM1 into a small counties.geojson with Croatian names."""
import json, sys

HR = {
 'Osijek-Baranja':'Osječko-baranjska','Vukovar-Syrmia':'Vukovarsko-srijemska','Brod-Posavina':'Brodsko-posavska',
 'Virovitica-Podravina':'Virovitičko-podravska','Požega-Slavonia':'Požeško-slavonska','Sisak-Moslavina':'Sisačko-moslavačka',
 'Bjelovar-Bilogora':'Bjelovarsko-bilogorska','Međimurje':'Međimurska','Koprivnica-Križevci':'Koprivničko-križevačka',
 'Varaždin':'Varaždinska','Krapina-Zagorje':'Krapinsko-zagorska','City of Zagreb':'Grad Zagreb','Zagreb County':'Zagrebačka',
 'Karlovac':'Karlovačka','Istria':'Istarska','Primorje-Gorski Kotar':'Primorsko-goranska','Lika-Senj':'Ličko-senjska',
 'Zadar County':'Zadarska','Šibenik-Knin':'Šibensko-kninska','Split-Dalmatia':'Splitsko-dalmatinska','Dubrovnik-Neretva':'Dubrovačko-neretvanska'}

def dp(pts, eps):
    if len(pts) < 3: return pts
    (x1,y1),(x2,y2) = pts[0], pts[-1]
    dx, dy = x2-x1, y2-y1; n = (dx*dx+dy*dy) ** .5 or 1e-12
    i, dmax = 0, 0
    for k in range(1, len(pts)-1):
        d = abs(dy*pts[k][0] - dx*pts[k][1] + x2*y1 - y2*x1) / n
        if d > dmax: i, dmax = k, d
    if dmax > eps: return dp(pts[:i+1], eps)[:-1] + dp(pts[i:], eps)
    return [pts[0], pts[-1]]

def ring(r, eps):
    h = len(r)//2
    pts = dp(r[:h+1], eps)[:-1] + dp(r[h:], eps)
    s = [[round(x,3), round(y,3)] for x,y in pts]
    return s if len(s) >= 4 else None

src, out, eps = sys.argv[1], sys.argv[2], float(sys.argv[3])
d = json.load(open(src))
feats = []
for f in d['features']:
    g = f['geometry']
    polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    np_ = [[rr for rr in (ring(r, eps) for r in p) if rr] for p in polys]
    np_ = [p for p in np_ if p]
    feats.append({'type':'Feature','properties':{'name':HR[f['properties']['shapeName']],'iso':f['properties']['shapeISO']},
                  'geometry':{'type':'MultiPolygon','coordinates':np_}})
json.dump({'type':'FeatureCollection','features':feats}, open(out,'w'), ensure_ascii=False, separators=(',',':'))
