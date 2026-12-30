# Wersja 683: e-winieta w czasie jazdy – lista „Przed nami”: „Płatna droga D1 · e-winieta – Czechy, Słowacja”; ok. 20 km wcześniej (tu: od razu)
# przypomnienie na ekranie; po minięciu początku drogi – znika z listy; ta sama droga po przeliczeniu trasy – bez powtórki; Węgry (M1) – „e-matrica”;
# polska A4 (płatna) – nic
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')
OUT='/tmp/shots/v683';os.makedirs(OUT,exist_ok=True)
SC={}
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
def pts(a,b):return [(a[0]+(b[0]-a[0])*k/40,a[1]+(b[1]-a[1])*k/40) for k in range(41)]
def route(a,b,steps):
    R=pts(a,b);co=[[y,x] for x,y in R];d=L(R);n=len(steps)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Start','ref':'','distance':0,'duration':0,'intersections':[{'location':co[0],'classes':[]}]}]
    for i,(ref,toll) in enumerate(steps):
        p=co[min(39,i*40//n)]
        st.append({'maneuver':{'type':'continue','modifier':'straight','location':p},'name':'','ref':ref,'distance':d/n,'duration':d/n/12,
                   'intersections':[{'location':p,'classes':(['toll','motorway'] if toll else [])}]*2})
    st.append({'maneuver':{'type':'arrive','location':co[-1]},'name':'','ref':'','distance':0,'duration':0,'intersections':[{'location':co[-1],'classes':[]}]})
    return {'code':'Ok','routes':[{'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/12,'legs':[{'steps':st}]}]}
async def osrm(rt,req):
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps(route(SC['a'],SC['b'],SC['st'])))
TOAST="()=>({v:$('evToast').style.display==='block',t1:$('evT1').textContent.replace(/\\u00a0/g,' '),t2:$('evT2').textContent.replace(/\\u00a0/g,' ')})"
SL="()=>{stepListOpen();const r=[...document.querySelectorAll('#stepList .slL>div')].map(x=>[(x.querySelector('.slT b')||{}).textContent,(x.querySelector('.slT small')||{}).textContent,(x.querySelector('.slD')||{}).textContent.replace(/\\u00a0/g,' '),(x.querySelector('.slI')||{}).className]);stepListClose();return r}"
async def start(pg,b):
    await pg.evaluate("(p)=>{F.to.pt={lat:p[0],lon:p[1],label:'Cel testowy'};F.to.el.value='Cel testowy';$('pick').style.display='flex';$('go').click()}",list(b))
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>500&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):return True
        await pg.wait_for_timeout(250)
    return False
async def toast(pg,f,ms=6000,pos=None):
    for i in range(ms//200):
        q=await pg.evaluate(TOAST)
        if f(q):return q
        if pos and i%3==2:await fix(pg,pos[0],pos[1],0,12)   # kolejne odczyty GPS (przypomnienie czeka, gdy na ekranie jest coś ważniejszego)
        await pg.wait_for_timeout(200)
    return await pg.evaluate(TOAST)
async def scen(p,a,b,steps):
    SC.update(a=a,b=b,st=steps)
    br,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=a[0],lon=a[1],app=APP,ls={'wxMap':'false','xhint':'true','hintSL':'1'},routes=[('https://router.project-osrm.org/route/**',osrm)])
    await goto(pg,a[0],a[1],hd=0,speed=0,zoom=1,tilt=50,wait=500)
    ok=await start(pg,b)
    return br,pg,logs,ok
async def main():
    t=T()
    async with async_playwright() as p:
        A=(50.4400,16.2400);B=(50.4400+2000/111195,16.2400)   # 2 km na północ; D1 od 1 km
        br,pg,logs,ok=await scen(p,A,B,[('',False),('D1',True)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(300)
        q=await toast(pg,lambda q:q['v'] and 'Płatna droga' in q['t1'],pos=A)
        t('przypomnienie: „Płatna droga D1 za 1,0 km” – „W Czechach i na Słowacji potrzebna jest e-winieta, kupiona przed wjazdem na płatny odcinek (edalnice.cz, eznamka.sk).”',
          ok and q['v'] and q['t1'].endswith('Płatna droga D1 za 1,0 km') and q['t2']=='W Czechach i na Słowacji potrzebna jest e‑winieta, kupiona przed wjazdem na płatny odcinek (edalnice.cz, eznamka.sk).',(ok,q))
        if not (q['v'] and 'Płatna droga' in q['t1']):
            await br.close();t.end();return
        await pg.screenshot(path=f'{OUT}/toast_{VER.split()[-1]}.png')
        r=await pg.evaluate(SL)
        v=[x for x in r if x[0] and x[0].startswith('Płatna droga')]
        t('„Przed nami”: „Płatna droga D1” · „e-winieta – Czechy, Słowacja” · ok. 1,0 km (ikona bramki)',len(v)==1 and v[0][0]=='Płatna droga D1' and v[0][1]=='e‑winieta – Czechy, Słowacja' and v[0][2] in ('1,0 km','990 m','980 m') and 'toll' in v[0][3],r)
        await pg.evaluate("()=>stepListOpen()");await pg.wait_for_timeout(300);await pg.screenshot(path=f'{OUT}/list_{VER.split()[-1]}.png');await pg.evaluate("()=>stepListClose()")
        s=await pg.evaluate("()=>aheadSay(6)")
        t('„co przed nami” słownie – „… płatna droga D1, potrzebna e-winieta”','płatna droga D1, potrzebna e-winieta' in s,s)
        await pg.evaluate("()=>{$('evToast').style.display='none';route.vgSaid=0;vgAhead(route.along||0)}");await pg.wait_for_timeout(300)
        q=await pg.evaluate(TOAST)
        t('przeliczona trasa z tą samą drogą – bez powtórki przypomnienia',not (q['v'] and 'Płatna droga' in q['t1']),q)
        for k in range(1,25):
            await fix(pg,A[0]+k*50/111195,A[1],0,12);await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(400)
        r=await pg.evaluate(SL)
        t('po minięciu początku D1 – pozycji już nie ma na liście',not [x for x in r if x[0] and x[0].startswith('Płatna droga')],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await br.close()
        # Węgry – M1
        A=(47.5500,18.8000);B=(47.5500+2000/111195,18.8000)
        br,pg,logs,ok=await scen(p,A,B,[('',False),('M1',True)])
        await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(300)
        q=await toast(pg,lambda q:q['v'] and 'Płatna droga' in q['t1'],pos=A)
        r=await pg.evaluate(SL);v=[x for x in r if x[0] and x[0].startswith('Płatna droga')]
        t('Węgry: „Płatna droga M1 za 1,0 km” – „Na Węgrzech potrzebna jest e-winieta (e-matrica) …”; na liście „e-winieta (e-matrica) – Węgry”',
          ok and q['v'] and q['t1'].endswith('Płatna droga M1 za 1,0 km') and q['t2']=='Na Węgrzech potrzebna jest e‑winieta (e‑matrica), kupiona przed wjazdem na autostradę.' and len(v)==1 and v[0][1]=='e‑winieta (e‑matrica) – Węgry',(ok,q,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Węgry)',not err,err[:3])
        await br.close()
        # Polska – A4
        A=(50.2000,19.3000);B=(50.2000+2000/111195,19.3000)
        br,pg,logs,ok=await scen(p,A,B,[('',False),('A4',True)])
        await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(1500)
        q=await pg.evaluate(TOAST);r=await pg.evaluate(SL)
        t('Polska – płatna A4: bez przypomnienia i bez pozycji „Płatna droga” (zostaje dotychczasowy znak „Opłaty”/bramki)',ok and not (q['v'] and 'Płatna droga' in q['t1']) and not [x for x in r if x[0] and x[0].startswith('Płatna droga')],(ok,q,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Polska)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
