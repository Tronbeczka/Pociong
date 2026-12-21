# Wersja 276: ostrzeżenie o kończącym się pasie – pas rozbiegowy przy cudzym wjeździe (trasa jezdnią główną) bez ostrzeżenia, ten sam pas po wjeździe
# łącznikiem – z ostrzeżeniem; pozostałe miejsca z testu wersji 213 bez zmian. Prawdziwe miejsca z wyciągu OSM Wrocławia (trasa narzucona), jazda z odczytami GPS.
import asyncio,sys,os,json,math,pickle,collections
sys.path.insert(0,'/tmp/pwt')
import h
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v276.html');VER=os.environ.get('VER','wersja 276')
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
def linkchain(lk,w1,w2,fwd=400):
    """trasa łącznikiem lk (i jego poprzednikiem, jeśli to też łącznik) na drogę w1, dalej w2 i ok. 400 m"""
    pts=[(a,b) for _,a,b in W[lk][1]];f=W[lk][1][0][0]
    pr=[w for w in N2W[f] if w!=lk and W[w][1][-1][0]==f and str(W[w][0].get('highway','')).endswith('_link')]
    if len(pr)==1:pts=[(a,b) for _,a,b in W[pr[0]][1]][:-1]+pts
    pts=pts+[(a,b) for _,a,b in W[w1][1]][1:];A=L(pts)
    nx=[(a,b) for _,a,b in W[w2][1]][1:];cur=w2
    while L(nx)<fwd:
        e=W[cur][1][-1][0];su=[w for w in N2W[e] if w!=cur and W[w][1][0][0]==e and W[w][0].get('highway')==W[cur][0].get('highway')]
        if len(su)!=1:break
        cur=su[0];nx+=[(a,b) for _,a,b in W[cur][1]][1:]
    return pts+nx,A
CASES=[   # nazwa, odcinek przed, odcinek po, oczekiwany fragment komunikatu (None – bez ostrzeżenia), łącznik (trasa nim wjeżdża) albo None
 ('Karkonoska: pas rozbiegowy z łącznika, trasa jezdnią główną',18930495,232096918,None,None),
 ('Karkonoska: wjazd tym łącznikiem – auto na kończącym się pasie',18930495,232096918,'kończy się prawy pas',161107530),
 ('obwodnica autostradowa: pas rozbiegowy, trasa jezdnią główną',111814404,350991003,None,None),
 ('obwodnica autostradowa: wjazd łącznikiem – auto na kończącym się pasie',111836201,350991003,'kończy się prawy pas',111814377),
 ('pl. Grunwaldzki 3→2, pierwszy pas „merge_to_right”',43582571,115123592,'kończy się lewy pas',None),
 ('Legnicka 3→2 w środku odcinka, bez strzałek',31281583,1284842796,'zwężenie z trzech do dwóch pasów',None),
 ('Czekoladowa 4→3 za skrzyżowaniem (pasy do skrętu: lewo|prosto|prosto|prawo)',20555257,232096920,None,None),
 ('Wyszyńskiego 3→2 (lewo|prosto|prosto;prawo – pas do skrętu)',115117542,316463088,None,None),
 ('Podwale 3→2 na skrzyżowaniu (bez strzałek)',43631337,16584747,None,None),
]
async def drive(pg,pts,A,exp,name):
    h.SYNTH_ROUTE=pts
    la,lo=pts[0];hd=bear(pts[0][0],pts[0][1],pts[2][0],pts[2][1]) if len(pts)>2 else 0
    await pg.evaluate("()=>{try{endNav()}catch(e){};window.__say=[];window.__box=[]}")
    await goto(pg,la,lo,hd=hd,speed=0,zoom=None,tilt=50,wait=600)   # (wersja 276) duży skok pozycji – kilka odczytów, żeby filtr skoków GPS przyjął nowe miejsce
    for k in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(300)
    await plan(pg,pts[-1][0],pts[-1][1])
    for _ in range(30):
        if await pg.evaluate("!!(route&&route.len>0)"):break
        await pg.wait_for_timeout(400)
    for _ in range(40):   # dane o pasach wzdłuż trasy
        if await pg.evaluate("LANEW.size>0&&!lnBusy&&!lnQ.length"):break
        await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(1500)
    RL=await pg.evaluate("route.len")
    d=0.0;box=[];sc=[]
    while d<min(RL-30,A+120):
        q=await pg.evaluate("(d)=>{const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+8));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",d)
        await fix(pg,q[0],q[1],q[2],12);await pg.wait_for_timeout(120)
        r=await pg.evaluate("()=>{const e=$('sig');return e.classList.contains('on')?$('sigt').textContent:''}")
        if r:box.append((round(d),r))
        for e in await pg.evaluate("()=>LEX.list.map(e=>({A:Math.round(e.A),side:e.side,n1:e.n1,n2:e.n2}))"):   # wykryte miejsca (dane o pasach wczytują się w trakcie jazdy)
            x0=next((x for x in sc if abs(e['A']-x['A'])<30),None)
            if x0 is None:e['d0']=e['d1']=round(d);sc.append(e)
            else:x0['d1']=round(d)   # (wersja 306) od którego do którego metra trasy miejsce było na liście
        d+=12
    sp=await pg.evaluate("window.__say")
    return sp,box,sc,RL
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1095,lon=17.03,app=APP)
        await goto(pg,51.1095,17.03,hd=0,speed=0,zoom=None,tilt=50,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=say;say=function(k,t){if(/^lane_end/.test(k))window.__say.push([k,t,Math.round(route?route.along:0)]);return o.apply(this,arguments)}}")
        for name,w1,w2,exp,lk in CASES:
            pts,A=linkchain(lk,w1,w2) if lk else chain(w1,w2)
            if lk:   # w1 tego przypadku to pierwszy odcinek drogi za łącznikiem – koniec pasa jest na końcu następnych odcinków z „merge_to_left”
                e=W[w1][1][-1][0];nx=[w for w in N2W[e] if w!=w1 and W[w][1][0][0]==e and W[w][0].get('highway')==W[w1][0].get('highway')]
                while nx and nx[0]!=w2:
                    A+=L([(a,b) for _,a,b in W[nx[0]][1]]);e=W[nx[0]][1][-1][0];c0=nx[0]
                    nx=[w for w in N2W[e] if w!=c0 and W[w][1][0][0]==e and W[w][0].get('highway')==W[c0][0].get('highway')]
            await pg.evaluate("()=>{}")
            sp,box,sc,RL=await drive(pg,pts,A,exp,name)
            P(f'  {name}: trasa {round(RL)} m, koniec odcinka przy {round(A)} m; wykryte {sc}; głos {sp}; okienko {box[:4]}')
            le=[x for x in box if 'pas' in x[1] and ('kończy' in x[1] or 'zwężenie' in x[1])]
            if exp:
                ok=len(sp)==1 and exp in sp[0][1] and any(abs(s['A']-A)<35 for s in sc) and 70<=A-sp[0][2]<=240 and le
                t(f'{name}: „{exp}” raz, ok. 80–240 m przed miejscem, w okienku',ok,(sp,sc,le[:3],round(A)))
            else:
                # (wersja 306) liczy się lista w oknie ostrzeżenia (ok. 200 m przed miejscem) – wcześniej, gdy dane o pasach jeszcze się doczytują, miejsce
                # bywało chwilowo na liście (bez ostrzeżenia głosem i w okienku), co czasem kończyło test niepowodzeniem
                t(f'{name}: bez ostrzeżenia',not sp and not le and not any(abs(s['A']-A)<60 and s['d1']>=A-200 for s in sc),(sp,sc,le[:3]))
        # krótki tryb mowy: krótkie zdanie
        h.SYNTH_ROUTE=None
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
