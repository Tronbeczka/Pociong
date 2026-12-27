#!/usr/bin/env python3
"""Strefy czystego transportu (SCT) w Polsce z OpenStreetMap – obrysy dla aplikacji.

Użycie: sct_pl.py poland.osm.pbf katalog_wyjściowy

W OSM strefa to relacja (rzadziej zamknięta linia) z tagiem boundary=low_emission_zone. Skrypt składa jej obrys
z linii (role outer i inner) i zapisuje plik sct.json: dla każdej strefy wybrane tagi (nazwa, strona z zasadami,
data startu, reguła motor_vehicle:conditional), prostokąt otaczający i pierścienie [lon, lat, lon, lat, …]
(5 miejsc po przecinku, uproszczone do ok. 2 m). Strefę z niepełnym obrysem (brak linii lub punktów w wyciągu,
obrys niezamknięty) skrypt pomija z komunikatem. Gdy nie znajdzie żadnej strefy, a poprzedni plik jakieś miał,
zostawia poprzedni (pusty wynik to raczej błąd danych niż zniesienie wszystkich stref naraz).
"""
import json, math, os, sys, datetime
import osmium

TAG = ('boundary', 'low_emission_zone')
KEEP = ('name', 'name:pl', 'website', 'url', 'start_date', 'end_date', 'motor_vehicle:conditional', 'zone:traffic', 'operator', 'description')
TOL = 2.0   # m – tolerancja upraszczania obrysu


def join_rings(parts):
    """Linie (listy id punktów) -> zamknięte pierścienie. ValueError, gdy obrysu nie da się zamknąć."""
    parts = [list(p) for p in parts if len(p) >= 2]
    rings = []
    while parts:
        cur = parts.pop(0)
        while cur[0] != cur[-1]:
            for i, p in enumerate(parts):
                if p[0] == cur[-1]:
                    cur = cur + p[1:]
                elif p[-1] == cur[-1]:
                    cur = cur + p[-2::-1]
                elif p[-1] == cur[0]:
                    cur = p[:-1] + cur
                elif p[0] == cur[0]:
                    cur = p[:0:-1] + cur
                else:
                    continue
                parts.pop(i)
                break
            else:
                raise ValueError('niezamknięty obrys')
        if len(cur) >= 4:
            rings.append(cur)
    return rings


def simplify(pts, tol):
    """Douglas–Peucker dla zamkniętego pierścienia [(lon, lat)] (pierwszy = ostatni), tolerancja w metrach."""
    n = len(pts)
    if n < 5:
        return pts
    lat0 = sum(p[1] for p in pts) / n
    kx, ky = math.cos(math.radians(lat0)) * 111195, 111195
    xy = [(p[0] * kx, p[1] * ky) for p in pts]
    keep = [False] * n
    keep[0] = keep[-1] = True
    far = max(range(n), key=lambda i: (xy[i][0] - xy[0][0]) ** 2 + (xy[i][1] - xy[0][1]) ** 2)
    keep[far] = True
    stack = [(0, far), (far, n - 1)]
    while stack:
        a, b = stack.pop()
        if b <= a + 1:
            continue
        ax, ay = xy[a]
        dx, dy = xy[b][0] - ax, xy[b][1] - ay
        L = dx * dx + dy * dy
        best, bi = -1.0, -1
        for i in range(a + 1, b):
            px, py = xy[i][0] - ax, xy[i][1] - ay
            t = 0.0 if L == 0 else max(0.0, min(1.0, (px * dx + py * dy) / L))
            d = math.hypot(px - t * dx, py - t * dy)
            if d > best:
                best, bi = d, i
        if best > tol:
            keep[bi] = True
            stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


def main(pbf, out):
    zones = []
    for r in osmium.FileProcessor(pbf, osmium.osm.RELATION).with_filter(osmium.filter.TagFilter(TAG)):
        mem = [(m.ref, 'inner' if m.role == 'inner' else 'outer') for m in r.members if m.type == 'w' and m.role in ('outer', 'inner', '')]
        zones.append({'t': 'r', 'id': r.id, 'tags': {k: r.tags[k] for k in KEEP if k in r.tags}, 'mem': list(dict.fromkeys(mem))})
    inrel = {ref for z in zones for ref, _ in z['mem']}
    for w in osmium.FileProcessor(pbf, osmium.osm.WAY).with_filter(osmium.filter.TagFilter(TAG)):
        nd = [n.ref for n in w.nodes]
        if w.id not in inrel and len(nd) >= 4 and nd[0] == nd[-1]:
            zones.append({'t': 'w', 'id': w.id, 'tags': {k: w.tags[k] for k in KEEP if k in w.tags}, 'nodes': nd})
    print('strefy w wyciągu:', len(zones), flush=True)
    wn = {}
    if inrel:
        for w in osmium.FileProcessor(pbf, osmium.osm.WAY).with_filter(osmium.filter.IdFilter(inrel)):
            wn[w.id] = [n.ref for n in w.nodes]
    nid = set()
    for l in wn.values():
        nid.update(l)
    for z in zones:
        if z['t'] == 'w':
            nid.update(z['nodes'])
    loc = {}
    if nid:
        for n in osmium.FileProcessor(pbf, osmium.osm.NODE).with_filter(osmium.filter.IdFilter(nid)):
            if n.location.valid():
                loc[n.id] = (n.location.lon, n.location.lat)
    res = []
    for z in zones:
        nm = z['tags'].get('name', '')
        try:
            if z['t'] == 'w':
                R = {'outer': [z['nodes']], 'inner': []}
            else:
                miss = [ref for ref, _ in z['mem'] if ref not in wn]
                if miss:
                    raise ValueError('brak %d linii w wyciągu' % len(miss))
                R = {ro: join_rings([wn[ref] for ref, r2 in z['mem'] if r2 == ro]) for ro in ('outer', 'inner')}
            if not R['outer']:
                raise ValueError('brak obrysu zewnętrznego')

            def coords(ring):
                pts = []
                for ref in ring:
                    if ref not in loc:
                        raise ValueError('brak punktu %d w wyciągu' % ref)
                    pts.append(loc[ref])
                return [v for p in simplify(pts, TOL) for v in (round(p[0], 5), round(p[1], 5))]
            o = [coords(r) for r in R['outer']]
            i = [coords(r) for r in R['inner']]
            xs = [v for r in o for v in r[0::2]]
            ys = [v for r in o for v in r[1::2]]
            res.append({'id': z['t'] + str(z['id']), 'tags': z['tags'], 'bb': [min(xs), min(ys), max(xs), max(ys)], 'o': o, 'i': i})
            print('strefa', z['t'] + str(z['id']), nm, '– pierścienie', len(o), '+', len(i), 'punkty', sum(len(r) // 2 for r in o + i), flush=True)
        except ValueError as e:
            print('pomijam strefę', z['t'] + str(z['id']), nm, '–', e, flush=True)
    path = os.path.join(out, 'sct.json')
    if not res and os.path.exists(path):
        try:
            if json.load(open(path, encoding='utf-8')).get('z'):
                print('brak stref w wyciągu – zostaje poprzedni plik', flush=True)
                return
        except Exception:
            pass
    os.makedirs(out, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump({'t': datetime.date.today().isoformat(), 'n': len(res), 'zrodlo': 'OpenStreetMap (ODbL)', 'z': res}, f, ensure_ascii=False, separators=(',', ':'))
    print('zapisano', path, 'stref:', len(res), flush=True)


if __name__ == '__main__':
    main(*sys.argv[1:3])
