# narzędzia do testów ostrzeżenia o kończącym się pasie (wersja 213): trasy wzdłuż dróg z wyciągu OSM Wrocławia
import pickle,math,collections
D=pickle.load(open('/tmp/wro/osm.pkl','rb'));W=D['W'];N2W=collections.defaultdict(list)
for wid,(tg,g) in W.items():
    if tg.get('highway'):
        for nid,a,b in g:N2W[nid].append(wid)
def bear(a1,o1,a2,o2):
    y=math.sin(math.radians(o2-o1))*math.cos(math.radians(a2));x=math.cos(math.radians(a1))*math.sin(math.radians(a2))-math.sin(math.radians(a1))*math.cos(math.radians(a2))*math.cos(math.radians(o2-o1))
    return (math.degrees(math.atan2(y,x))+360)%360
def L(p):return sum(math.hypot((p[i][0]-p[i-1][0])*111195,(p[i][1]-p[i-1][1])*111195*math.cos(math.radians(p[i][0]))) for i in range(1,len(p)))
def chain(w1,w2,back=650,fwd=400):
    """trasa wzdłuż drogi: odcinki przed w1 (do ok. 650 m) + w1 + w2 + odcinki dalej (do ok. 400 m); zwraca punkty i metr trasy, w którym kończy się w1"""
    pts=[(a,b) for _,a,b in W[w1][1]];cur=w1
    while L(pts)<back:
        f=W[cur][1][0][0];pr=[w for w in N2W[f] if w!=cur and W[w][1][-1][0]==f and W[w][0].get('oneway') in ('yes',None) and W[w][0].get('highway')==W[cur][0].get('highway')]
        if len(pr)!=1:break
        cur=pr[0];pts=[(a,b) for _,a,b in W[cur][1]][:-1]+pts
    A=L(pts);nx=[(a,b) for _,a,b in W[w2][1]][1:];cur=w2
    while L(nx)<fwd:
        e=W[cur][1][-1][0];su=[w for w in N2W[e] if w!=cur and W[w][1][0][0]==e and W[w][0].get('highway')==W[cur][0].get('highway')]
        if len(su)!=1:break
        cur=su[0];nx+=[(a,b) for _,a,b in W[cur][1]][1:]
    return pts+nx,A
