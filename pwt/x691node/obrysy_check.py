import json
from shapely.geometry import Polygon,Point
R=json.load(open('/tmp/ctry/ctry.json'))
def dec(s):
    i=0;a=o=0;pts=[]
    def nxt():
        nonlocal i
        sh=r=0
        while True:
            b=ord(s[i])-63;i+=1;r|=(b&0x1f)<<sh;sh+=5
            if b<0x20:break
        return ~(r>>1) if r&1 else r>>1
    while i<len(s):
        a+=nxt();o+=nxt();pts.append((o/1000,a/1000))
    return pts
P={k:[Polygon(dec(x)) for x in v] for k,v in R.items()}
def at(la,lo):
    p=Point(lo,la)
    for k,v in P.items():
        if any(q.contains(p) for q in v):return k
    return None
def bd(la,lo):
    p=Point(lo,la);m=1e9
    for k,v in P.items():
        for q in v:m=min(m,q.exterior.distance(p))
    return round(m*111.2*0.65,1)
T=[('Görlitz DE',51.1466,14.9766,'DE'),('Zgorzelec PL',51.1520,15.0164,'PL'),('Frankfurt/O DE',52.3416,14.5507,'DE'),('Słubice PL',52.3500,14.5650,'PL'),
   ('Cieszyn PL',49.7490,18.6320,'PL'),('Český Těšín CZ',49.7460,18.6230,'CZ'),('Gorzyczki PL',49.9306,18.3929,'PL'),('Věřňovice CZ',49.9160,18.3720,'CZ'),
   ('Chyżne PL',49.4170,19.6670,'PL'),('Trstená SK',49.3610,19.6130,'SK'),('Kudowa PL',50.4430,16.2440,'PL'),('Náchod CZ',50.4160,16.1630,'CZ'),
   ('Budzisko PL',54.3700,22.9650,'PL'),('Kalvarija LT',54.4140,23.2280,'LT'),('Kaliningrad RU',54.7100,20.5100,None),('Salzburg AT',47.8000,13.0400,'AT'),
   ('Freilassing DE',47.8400,12.9800,'DE'),('Kufstein AT',47.5830,12.1700,'AT'),('Kiefersfelden DE',47.6130,12.1900,'DE'),('Gries/Brenner AT',47.0400,11.4800,'AT'),
   ('Vipiteno IT',46.8970,11.4300,None),('Bratislava SK',48.1480,17.1070,'SK'),('Hainburg AT',48.1460,16.9420,'AT'),('Mosonmagyaróvár HU',47.8700,17.2700,'HU'),
   ('Nickelsdorf AT',47.9400,17.0700,'AT'),('Spielfeld AT',46.7100,15.6400,'AT'),('Šentilj SI',46.6800,15.6500,'SI'),('Rosenbach AT',46.5800,14.0300,'AT'),
   ('Hrušica SI',46.4700,14.0200,'SI'),('Basel CH',47.5600,7.5900,'CH'),('Wrocław PL',51.1079,17.0385,'PL'),('Hel PL',54.6080,18.8000,'PL'),('Świnoujście PL',53.9100,14.2470,'PL'),
   ('Ahlbeck DE',53.9400,14.1900,'DE'),('Lwów UA',49.8400,24.0300,None),('Brześć BY',52.0970,23.7340,None),('Terespol PL',52.0750,23.6160,'PL')]
bad=0
for nm,la,lo,e in T:
    g=at(la,lo);ok=g==e
    if not ok:bad+=1
    print(('ok ' if ok else 'ZŁE'),nm,g,'granica ok.',bd(la,lo),'km')
print('złych',bad)
