# Wersja 703: obrysy krajów (Natural Earth 1:10m) z dodatkiem pasa morza przy brzegu (bufor 0,045° minus ląd innych krajów z buforem 0,0225°) – uproszczony brzeg
# nie „ucina” nadmorskich miast (Split, Wenecja, Konstanca), a granice lądowe zostają jak w 691; potem uproszczenie 0,003° i zapis jak „encoded polyline” (0,001°)
import json,sys
from shapely.geometry import shape,box
from shapely.ops import unary_union
d=json.load(open('/tmp/ne/ne10.geojson'))
W={'POL':'PL','DEU':'DE','CZE':'CZ','SVK':'SK','AUT':'AT','HUN':'HU','SVN':'SI','CHE':'CH','LTU':'LT','HRV':'HR','ITA':'IT','BIH':'BA','SRB':'RS','ROU':'RO','BGR':'BG'}
import os
if os.environ.get('W708'):W.update({'NLD':'NL','BEL':'BE','LUX':'LU','DNK':'DK','FRA':'FR'})   # Wersja 708
tol=0.003;BUF=float(sys.argv[1]) if len(sys.argv)>1 else 0.045
EU=box(-12,33,45,72)
G={};O=[]
for f in d['features']:
    a=f['properties'].get('ADM0_A3');g=shape(f['geometry'])
    if not g.intersects(EU):continue
    g=g.buffer(0)
    if a in ('FRA','NLD'):g=g.intersection(EU)   # 708: tylko Europa (bez terytoriów zamorskich); pozostałe kraje – bez zmian względem 703
    if a in W:G[W[a]]=g
    O.append((a,g))
def enc(v):
    v=~(v<<1) if v<0 else (v<<1);s=''
    while v>=0x20:s+=chr((0x20|(v&0x1f))+63);v>>=5
    return s+chr(v+63)
def ring(coords):
    out='';pa=po=0
    for lon,lat in coords[:-1]:
        a=round(lat*1000);o=round(lon*1000);out+=enc(a-pa)+enc(o-po);pa,po=a,o
    return out
R={};P={}
for a3,k in W.items():
    g=G[k]
    others=unary_union([h for (b,h) in O if b!=a3 and h.intersects(g.buffer(BUF*2))])
    ex=g.union(g.buffer(BUF).difference(others.buffer(BUF/2))) if BUF>0 else g   # pas morza nie bliżej niż ok. 2 km od lądu innego kraju (Neum, Triest, Koper)
    polys=[ex] if ex.geom_type=='Polygon' else list(ex.geoms)
    polys=[q for q in polys if q.area>0.01]
    rs=[];n=0
    for q in polys:
        s=q.simplify(tol,preserve_topology=True)
        rs.append(ring(list(s.exterior.coords)));n+=len(s.exterior.coords)-1
    R[k]=rs;P[k]=n
js=json.dumps(R,ensure_ascii=True,separators=(',',':'))
open(os.environ.get('OUTJ','/tmp/ctry3/ctry.json'),'w').write(js)
print('bufor',BUF,'bajtów',len(js),{k:(len(v),P[k]) for k,v in R.items()})
