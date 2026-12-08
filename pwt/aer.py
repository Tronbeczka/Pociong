# Sztuczne „zdjęcie lotnicze” do testów: drogi z OSM (wyciąg /tmp/wro/osm.pkl) w prawdziwej szerokości, z liniami pasów (EPSG:3857, kafelki 256 px).
# Szerokość pasa jak w aplikacji (olLW); liczba pasów z tagów lanes / lanes:forward / lanes:backward / oneway; bez tagu: dwukierunkowa 1+1, jednokierunkowa 1 pas.
import math,io,random,sys
sys.path.insert(0,'/tmp/pwt')
from PIL import Image,ImageDraw
from ovp import data
HWC={'motorway':'mw','motorway_link':'mwl','trunk':'mw','trunk_link':'mwl','primary':'pr','primary_link':'pr','secondary':'sc','secondary_link':'sc','tertiary':'tr','tertiary_link':'tr','unclassified':'rs','residential':'rs','living_street':'rs','service':'sv'}
def LW(k):return 3.6 if k in('mw','mwl') else 3.4 if k=='pr' else 3.25 if k=='sc' else 3.1 if k=='tr' else 2.9 if k=='rs' else 2.7
def nn(v):
    import re
    m=re.match(r'\s*(\d+)',v or '');return int(m.group(1)) if m else 0
def lanes(tg):
    """(nf, nb, c, ow): pasy zgodnie z kierunkiem rysowania, przeciwnie, środkowe; ow – jednokierunkowa (1 / -1 / 0)"""
    o=tg.get('oneway');ow=0;hw=tg.get('highway','')
    if o in('yes','true','1'):ow=1
    elif o in('-1','reverse'):ow=-1
    elif o!='no' and (hw in('motorway','motorway_link') or tg.get('junction') in('roundabout','circular')):ow=1
    n=nn(tg.get('lanes'));nf=nn(tg.get('lanes:forward'));nb=nn(tg.get('lanes:backward'));c=nn(tg.get('lanes:both_ways'))
    cnt=lambda v:len(v.split('|')) if v else 0
    tf=tg.get('turn:lanes:forward') or (tg.get('turn:lanes') if ow==1 else '') or ''
    tb=tg.get('turn:lanes:backward') or (tg.get('turn:lanes') if ow==-1 else '') or ''
    if ow==1:nf=nf or n or cnt(tf) or (2 if hw in('motorway','trunk') else 1);nb=0;c=0
    elif ow==-1:nb=nb or n or cnt(tb) or 1;nf=0;c=0
    elif n:
        if nf and not nb:nb=max(0,n-nf-c)
        elif nb and not nf:nf=max(0,n-nb-c)
        elif not nf and not nb:
            c=c or (n%2)
            if c>=n:c=0
            nf=nb=(n-c)//2
            if nf==0:nf=nb=1;c=0
    else:
        nf=nf or cnt(tf);nb=nb or cnt(tb)
        if nf and not nb:nb=1
        elif nb and not nf:nf=1
        if not nf and not nb:
            if hw=='service':nf,nb=1,0   # jeden pas (środek)
            else:nf,nb=1,1
    return nf,nb,c,ow
_D=None;_N=None
def _noise():
    global _N
    if _N is None:
        random.seed(3);_N=Image.new('RGB',(256,256));px=_N.load()
        for y in range(256):
            for x in range(256):v=random.randint(-10,10);px[x,y]=(88+v,104+v,74+v)
    return _N
def tile(z,x,y):
    global _D
    if _D is None:_D=data()
    D=_D;W=D['W'];G=D['G'];n=2**z
    lon0=x/n*360-180;lon1=(x+1)/n*360-180
    lat0=math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n))));lat1=math.degrees(math.atan(math.sinh(math.pi*(1-2*(y+1)/n))))
    mpp=156543.03*math.cos(math.radians((lat0+lat1)/2))/n   # m na piksel
    def P(la,lo):return (((lo+180)/360*n-x)*256,((1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*n-y)*256)
    m=40/111195
    ids=set()
    for cy in range(int((lat1-m)//G),int((lat0+m)//G)+1):
        for cx in range(int((lon0-m*1.6)//G),int((lon1+m*1.6)//G)+1):ids.update(D['wg'].get((cy,cx),()))
    im=_noise().copy();d=ImageDraw.Draw(im)
    roads=[]
    for wid in ids:
        tg,g=W[wid];hw=tg.get('highway')
        if hw not in HWC:continue
        if tg.get('tunnel') not in(None,'no','building_passage'):continue
        if tg.get('area')=='yes':continue
        k=HWC[hw];nf,nb,c,ow=lanes(tg);N=nf+nb+c;L=LW(k)
        pts=[P(p[1],p[2]) for p in g]
        roads.append((pts,N,nb,c,L/mpp))
    for pts,N,nb,c,lp in roads:   # asfalt
        d.line(pts,fill=(62,62,66),width=max(1,int(round(N*lp))),joint='curve')
        for q in (pts[0],pts[-1]):r=N*lp/2;d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r],fill=(62,62,66))
    def offs(pts,o):   # linia przesunięta o o px w prawo od kierunku rysowania (osobno każdy odcinek)
        out=[]
        for i in range(len(pts)-1):
            (ax,ay),(bx,by)=pts[i],pts[i+1];dx=bx-ax;dy=by-ay;Ln=math.hypot(dx,dy)
            if Ln<1e-6:continue
            rx,ry=-dy/Ln,dx/Ln;out.append(((ax+rx*o,ay+ry*o),(bx+rx*o,by+ry*o)))
        return out
    for pts,N,nb,c,lp in roads:   # linie pasów: przerywane między pasami, ciągłe między kierunkami
        for i in range(1,N):
            o=(-N/2+i)*lp;solid=(nb>0 and (i==nb or i==nb+c))
            for (a,b) in offs(pts,o):
                if solid:d.line([a,b],fill=(235,235,225),width=2)
                else:   # kreska 3 m, przerwa 3 m
                    Ln=math.hypot(b[0]-a[0],b[1]-a[1]);per=6.0/mpp;on=3.0/mpp;t=0.0
                    while t<Ln:
                        t2=min(Ln,t+on);d.line([(a[0]+(b[0]-a[0])*t/Ln,a[1]+(b[1]-a[1])*t/Ln),(a[0]+(b[0]-a[0])*t2/Ln,a[1]+(b[1]-a[1])*t2/Ln)],fill=(235,235,225),width=2);t+=per
    b=io.BytesIO();im.save(b,'JPEG',quality=90);return b.getvalue()
if __name__=='__main__':
    # kafelek z centrum Wrocławia do obejrzenia
    z=19;la,lo=51.1075,17.0405;n=2**z;x=int((lo+180)/360*n);y=int((1-math.log(math.tan(math.radians(la))+1/math.cos(math.radians(la)))/math.pi)/2*n)
    open('/tmp/shots/aer_tile.jpg','wb').write(tile(z,x,y));print('ok',x,y)
