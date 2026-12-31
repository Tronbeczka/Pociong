# Wersja 697: planer – przy trasie przez granicę w opisie trasy „ · kraje: Polska → Czechy → Austria” (po kolei); trasa krajowa, krótki wjazd
# za granicę i powrót (ok. 0,7 km), trasa do kraju spoza obrysów (Włochy) – bez listy; po wyborze innej trasy – jej kraje
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')
OUT='/tmp/shots/v697';os.makedirs(OUT,exist_ok=True)
SC={}
def dd(a,b):return math.hypot((b[0]-a[0])*111195,(b[1]-a[1])*111195*math.cos(math.radians(a[0])))
def route(P):
    o={'code':'Ok','routes':[rob(P)]}
    if SC.get('P2'):o['routes'].append(rob(SC['P2']))
    return o
def rob(P):
    R=[]
    for i in range(1,len(P)):
        for k in range(20):R.append((P[i-1][0]+(P[i][0]-P[i-1][0])*k/20,P[i-1][1]+(P[i][1]-P[i-1][1])*k/20))
    R.append(tuple(P[-1]));co=[[y,x] for x,y in R];d=sum(dd(R[i-1],R[i]) for i in range(1,len(R)))
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Start','ref':'','distance':d,'duration':d/25,'intersections':[{'location':co[0],'classes':[]}]},
        {'maneuver':{'type':'arrive','location':co[-1]},'name':'','ref':'','distance':0,'duration':0,'intersections':[{'location':co[-1],'classes':[]}]}]
    return {'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/25,'legs':[{'steps':st}]}
async def osrm(rt,req):
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps(route(SC['P'])))
CASES=[('Racibórz → Wiedeń',[(50.09,18.22),(48.21,16.37)],' · kraje: Polska → Czechy → Austria'),
       ('Kraków → Budapeszt',[(50.06,19.94),(47.50,19.04)],' · kraje: Polska → Słowacja → Węgry'),
       ('Wrocław → Opole (krajowa)',[(51.10,17.03),(50.67,17.93)],''),
       ('Kudowa: ok. 0,7 km w Czechach i z powrotem',[(50.47,16.30),(50.443,16.244),(50.42228,16.18184),(50.443,16.244),(50.50,16.40)],''),
       ('Wrocław → Wenecja (Włochy poza obrysami)',[(51.10,17.03),(45.44,12.33)],'') if not (VER.split()[-1].isdigit() and int(VER.split()[-1])>=703) else
       ('Wrocław → Wenecja (od 703 Włochy w obrysach)',[(51.10,17.03),(45.44,12.33)],' · kraje: Polska → Czechy → Austria → Włochy'),
       ('Szczecin → Berlin',[(53.43,14.55),(52.52,13.40)],' · kraje: Polska → Niemcy')]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=50.09,lon=18.22,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        first=True
        for nm,P,exp in CASES:
            SC['P']=P;a=P[0];bb=P[-1]
            await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
            ok=False
            for _ in range(80):
                if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):ok=True;break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(300)
            ri=await pg.evaluate("()=>$('rinfo').textContent")
            if first and not (ok and exp in ri):
                t(f'{nm}: w opisie trasy „{exp.strip(" ·")}”',False,(ok,ri[:300]));await b.close();t.end();return
            first=False
            if exp:
                i=ri.find(exp);km=ri.find(' km')
                t(f'{nm}: w opisie trasy „{exp.strip(" ·")}” (po długości trasy)',ok and i>0 and km>0 and i>km and ri.count('kraje:')==1,(ok,ri[:300]))
            else:
                t(f'{nm}: bez listy krajów',ok and 'kraje:' not in ri,(ok,ri[:300]))
            if nm.startswith('Racibórz'):await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        # dwie trasy: prosto przez Czechy i przez Skalicę (Słowacja) – po wyborze drugiej opis „Wybrana trasa: … · kraje: …” z jej krajami
        SC['P']=[(50.09,18.22),(48.21,16.37)];SC['P2']=[(50.09,18.22),(48.85,17.23),(48.21,16.37)]
        await goto(pg,50.09,18.22,hd=90,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel z wyborem',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",[48.21,16.37])
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(planRoute.alts&&planRoute.alts.length===2&&$('rinfo').textContent.includes('Trasa'))"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(300)
        r1=await pg.evaluate("()=>$('rinfo').textContent")
        await pg.evaluate("()=>applyAlt(1)");await pg.wait_for_timeout(500)
        r2=await pg.evaluate("()=>$('rinfo').textContent")
        t('dwie trasy: najpierw „kraje: Polska → Czechy → Austria”, po wyborze drugiej „Wybrana trasa: … · kraje: Polska → Czechy → Słowacja → Austria”',
          ok and ' · kraje: Polska → Czechy → Austria' in r1 and r2.startswith('Wybrana trasa:') and r2.endswith(' · kraje: Polska → Czechy → Słowacja → Austria'),(ok,r1[:200],r2))
        SC['P2']=None
        t('bez błędów w konsoli',not [l for l in logs if 'pageerror' in l.lower() or 'TypeError' in l],logs[-5:])
        await b.close()
    t.end()
asyncio.run(main())
