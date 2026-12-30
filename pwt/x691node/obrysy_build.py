# kraje (Natural Earth 1:10m, domena publiczna) → uproszczone obrysy zakodowane jak „encoded polyline” (precyzja 0,001°)
import json,sys
from shapely.geometry import shape,box
d=json.load(open('/tmp/ne/ne10.geojson'))
W={'POL':'PL','DEU':'DE','CZE':'CZ','SVK':'SK','AUT':'AT','HUN':'HU','SVN':'SI','CHE':'CH','LTU':'LT'}
tol=float(sys.argv[1]) if len(sys.argv)>1 else 0.004
def enc(v):
    v=~(v<<1) if v<0 else (v<<1);s=''
    while v>=0x20:s+=chr((0x20|(v&0x1f))+63);v>>=5
    return s+chr(v+63)
def ring(coords):
    out='';pa=po=0
    for lon,lat in coords[:-1]:
        a=round(lat*1000);o=round(lon*1000);out+=enc(a-pa)+enc(o-po);pa,po=a,o
    return out
R={};tot=0;pts=0
for f in d['features']:
    a=f['properties'].get('ADM0_A3')
    if a not in W:continue
    g=shape(f['geometry'])
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    polys=[q for q in polys if q.area>0.01]
    rs=[]
    for q in polys:
        s=q.simplify(tol,preserve_topology=True)
        rs.append(ring(list(s.exterior.coords)));pts+=len(s.exterior.coords)-1
    R[W[a]]=rs
js=json.dumps(R,ensure_ascii=True,separators=(',',':'))
open('/tmp/ctry/ctry.json','w').write(js)
print('punktów',pts,'bajtów',len(js),{k:len(v) for k,v in R.items()})
