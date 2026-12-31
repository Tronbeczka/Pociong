# Wersja 718: promy – trasa z OSRM z rejsem (mode „ferry”): Gdańsk → Gdynia → prom → Karlskrona → Kalmar: kroki „ferry” i „ferry_out” („Wjedź na prom”,
# „Zjedź z promu”, głosem „Proszę wjechać na prom” / „Proszę zjechać z promu”); karta trasy – „ · prom 10 h 30 min”, koszt paliwa bez rejsu; „kraje: Polska →
# Szwecja” mimo morza; w czasie jazdy: „na trasę ok. … l” bez rejsu; na promie 2 km od linii promu (10 odczytów, 8 m/s) – bez przeliczania trasy i bez
# „Poza trasą”; trasa bez promu – bez dopisku na karcie
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v718.html');VER=os.environ.get('VER','wersja 718')
OUT='/tmp/shots/v718';os.makedirs(OUT,exist_ok=True)
SC={'n':0,'fer':True}
def dd(a,b):return math.hypot((b[0]-a[0])*111195,(b[1]-a[1])*111195*math.cos(math.radians((a[0]+b[0])/2)))
def L(R):return sum(dd(R[i-1],R[i]) for i in range(1,len(R)))
def seg(P,k=20):
    R=[]
    for i in range(1,len(P)):
        for j in range(k):R.append((P[i-1][0]+(P[i][0]-P[i-1][0])*j/k,P[i-1][1]+(P[i][1]-P[i-1][1])*j/k))
    R.append(tuple(P[-1]));return R
A=[(54.352,18.646),(54.42,18.60),(54.533,18.560)]
FR=[(54.533,18.560),(54.60,18.85),(55.00,18.60),(55.50,17.50),(55.95,16.30),(56.104,15.655)]
B=[(56.104,15.655),(56.161,15.587),(56.40,15.95),(56.663,16.356)]
FD=37800
def build():
    if SC['fer']:
        ra,rf,rb=seg(A),seg(FR),seg(B);R=ra+rf[1:]+rb[1:];la,lf,lb=L(ra),L(rf),L(rb)
    else:
        ra=seg(B);R=ra;la,lf,lb=L(ra),0,0
    co=[[y,x] for x,y in R];I=lambda p:[{'location':[p[1],p[0]],'classes':[]}]
    st=[{'maneuver':{'type':'depart','location':co[0]},'mode':'driving','name':'Start','ref':'','distance':la,'duration':la/20,'intersections':I(R[0])}]
    if SC['fer']:
        st.append({'maneuver':{'type':'notification','modifier':'straight','location':[FR[0][1],FR[0][0]]},'mode':'ferry','name':'Gdynia – Karlskrona','ref':'','distance':lf,'duration':FD,'intersections':I(FR[0])})
        st.append({'maneuver':{'type':'notification','modifier':'right','location':[B[0][1],B[0][0]]},'mode':'driving','name':'','ref':'E22','distance':lb,'duration':lb/20,'intersections':I(B[0])})
    st.append({'maneuver':{'type':'arrive','location':co[-1]},'mode':'driving','name':'','ref':'','distance':0,'duration':0,'intersections':I(R[-1])})
    d=la+lf+lb;du=la/20+(FD if SC['fer'] else 0)+lb/20
    return {'code':'Ok','routes':[{'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':du,'legs':[{'steps':st}]}]},la,lf,lb
async def osrm(rt,req):
    SC['n']+=1
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps(build()[0]))
async def plan(pg,a,bb):
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value='';showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
    for _ in range(100):
        if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):return True
        await pg.wait_for_timeout(250)
    return False
def offs(p,q,m):   # punkt p przesunięty o m metrów w prawo od kierunku p→q
    br=math.atan2((q[1]-p[1])*math.cos(math.radians(p[0])),q[0]-p[0]);n=br+math.pi/2
    return (p[0]+m*math.cos(n)/111195,p[1]+m*math.sin(n)/(111195*math.cos(math.radians(p[0])))),math.degrees(br)%360
async def main():
    t=T()
    async with async_playwright() as p:
        P0,hd=offs(FR[3],FR[4],2000)   # na morzu: 2 km od linii promu, ok. 1/3 rejsu przed Szwecją
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=P0[0],lon=P0[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        ok=await plan(pg,P0,B[-1])
        _,la,lf,lb=build()
        q=await pg.evaluate("()=>{const r=planRoute.r;return {ri:$('rinfo').textContent,st:(r.steps||[]).map(s=>[s.type,s.fe||0]),card:[...$('altlist').querySelectorAll('.rcs')].map(e=>e.textContent.replace(/\\u00a0/g,' ')),sum:(($('zginfo').querySelector('summary')||{}).textContent||'')}}")
        t('kroki z OSRM: depart, „ferry” (rejs, fe=1), „ferry_out” (pierwszy po rejsie), arrive',ok and q['st']==[['depart',0],['ferry',1],['ferry_out',0],['arrive',0]],(ok,q['st']))
        if not (ok and q['st'] and q['st'][1][0]=='ferry'):
            await b.close();t.end();return
        t('karta trasy: „ · prom 10 h 30 min”; „kraje: Polska → Szwecja” mimo morza; ramka „Przepisy za granicą: Szwecja”',
          len(q['card'])==1 and ' · prom 10 h 30 min' in q['card'][0] and ' · kraje: Polska → Szwecja' in q['ri'] and q['sum']=='Przepisy za granicą: Szwecja',q)
        r=await pg.evaluate("()=>{fuel.cons=7;fuel.price=6.5;fuel.ev=false;renderAlts();return [...$('altlist').querySelectorAll('.rcs')].map(e=>e.textContent.replace(/\\u00a0/g,' '))}")
        z=(la+lb)/1000*7/100*6.5;exp=' · paliwo ok. '+(f'{z:.1f}'.replace('.',',') if z<10 else str(round(z)))+' zł'
        t(f'koszt paliwa na karcie bez rejsu ({(la+lb)/1000:.0f} km z {(la+lf+lb)/1000:.0f} km): „{exp.strip(" ·")}”',len(r)==1 and exp in r[0],(r,exp))
        q=await pg.evaluate("()=>{const S=planRoute.r.steps;return [navStep(S[1]).vb,navStep(S[2]).vb,navSay(S[1]),navSay(S[2])]}")
        t('„Wjedź na prom”, „Zjedź z promu”; głosem „Proszę wjechać na prom”, „Proszę zjechać z promu”',q==['Wjedź na prom','Zjedź z promu','Proszę wjechać na prom','Proszę zjechać z promu'],q)
        await pg.evaluate("(p)=>{F.to.pt={lat:p[0],lon:p[1],label:'Cel testowy'};F.to.el.value='Cel testowy';$('pick').style.display='flex';$('go').click()}",list(B[-1]))
        st=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(route&&route.len>500&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):st=True;break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(500)
        n0=SC['n'];sid=await pg.evaluate("()=>route&&route.sid")
        q=await pg.evaluate("()=>{const f=ferRem(route,0),n=fuelNeed();return {f:Math.round(f),len:Math.round(route.len),q:n&&n.q,a:[ferAt(route,route.len*0.5),ferAt(route,1000),ferAt(route,route.len-1000)]}}")
        t('w czasie jazdy: rejs ok. '+str(round(lf/1000))+' km przed nami (ferRem), środek trasy na promie, początek i koniec – nie',st and abs(q['f']-lf)<2000 and q['a']==[True,False,False],(st,q,round(lf)))
        hd2=hd;pts=[]
        for k in range(10):
            pts.append((P0[0]+k*8*math.cos(math.radians(hd2))/111195,P0[1]+k*8*math.sin(math.radians(hd2))/(111195*math.cos(math.radians(P0[0])))))
        for pt in pts:
            await fix(pg,pt[0],pt[1],hd2,8);await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(600)
        r=await pg.evaluate("()=>({sid:route&&route.sid,off:route&&Math.round(route.off||0),txt:nav&&nav.txt,offN:route&&route.offN})")
        t('na promie 2 km od linii promu (10 odczytów, 8 m/s): bez przeliczania trasy, bez „Poza trasą” – następny manewr „Zjedź z promu”',
          st and SC['n']==n0 and r['sid']==sid and r['off']>1500 and r['offN']==0 and str(r['txt']).startswith('Zjedź z promu'),(st,SC['n'],n0,sid,r))
        await pg.screenshot(path=f'{OUT}/na_promie_{VER.split()[-1]}.png')
        q=await pg.evaluate("()=>{const n=fuelNeed();return n&&n.q}")
        exp2=await pg.evaluate("()=>Math.max(0,route.len-(route.along||0)-ferRem(route,route.along||0))/1000*fuel.cons/100")
        t('„na trasę ok. … l” – bez reszty rejsu',q is not None and abs(q-exp2)<1e-6 and q<(lf/2+lb)/1000*7/100+1,(q,exp2))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        SC['fer']=False
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=B[0][0],lon=B[0][1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        ok=await plan(pg,B[0],B[-1])
        q=await pg.evaluate("()=>({card:[...$('altlist').querySelectorAll('.rcs')].map(e=>e.textContent),st:(planRoute.r.steps||[]).map(s=>s.type)})")
        t('trasa bez promu (Karlskrona → Kalmar): bez „prom” na karcie, kroki bez zmian',ok and len(q['card'])==1 and 'prom' not in q['card'][0] and q['st']==['depart','arrive'],(ok,q))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (bez promu)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
