# Wersja 685: e-winieta w planerze – ramka z przyciskiem „Trasa bez dróg płatnych”: dotknięcie włącza „Bez dróg płatnych” (opcja zapisana) i liczy trasę
# od nowa z wykluczeniem dróg płatnych; nowa trasa bez nich – bez notatki; gdy opcja włączona, a trasa wciąż prowadzi drogą z e-winietą – notatka bez przycisku
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v685.html');VER=os.environ.get('VER','wersja 685')
OUT='/tmp/shots/v685';os.makedirs(OUT,exist_ok=True)
SC={'ign':False};URLS=[]
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
def route(a,b,steps):
    R=[(a[0]+(b[0]-a[0])*k/20,a[1]+(b[1]-a[1])*k/20) for k in range(21)];co=[[y,x] for x,y in R];d=L(R);n=len(steps)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Start','ref':'','distance':0,'duration':0,'intersections':[{'location':co[0],'classes':[]}]}]
    for i,(ref,toll) in enumerate(steps):
        p=co[min(19,1+i*(18//max(1,n)))]
        st.append({'maneuver':{'type':'continue','modifier':'straight','location':p},'name':'','ref':ref,'distance':d/n,'duration':d/n/25,
                   'intersections':[{'location':p,'classes':(['toll','motorway'] if toll else ['motorway'])}]*2})
    st.append({'maneuver':{'type':'arrive','location':co[-1]},'name':'','ref':'','distance':0,'duration':0,'intersections':[{'location':co[-1],'classes':[]}]})
    return {'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/25,'legs':[{'steps':st}]}
A=(50.44,16.24);B=(50.40,16.15)
async def osrm(rt,req):
    URLS.append(req.url)
    ex='exclude=' in req.url and 'toll' in req.url.split('exclude=')[1].split('&')[0]
    st=[('',False),('D1',True)] if (not ex or SC['ign']) else [('',False),('E50',False)]
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':[route(A,B,st)]}))
CON="""(sel)=>{const k=document.querySelector(sel);if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
VG="()=>{const e=$('vginfo');return e?{t:e.textContent,b:[...e.querySelectorAll('button')].map(x=>x.textContent),vis:getComputedStyle(e).display!=='none'}:null}"
async def plan(pg,label):
    await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('vginfo')&&($('vginfo').textContent='');showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:x[2],sub:'',label:x[2],lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",[B[0],B[1],label])
    for _ in range(80):
        if await pg.evaluate("()=>!!(planRoute.r&&$('rinfo').textContent.includes('Trasa'))"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(400)
    return await pg.evaluate(VG)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=200,speed=0,zoom=1,tilt=50,wait=400)
        v=await plan(pg,'Cel testowy')
        t('trasa z D1: notatka o e-winiecie z przyciskiem „Trasa bez dróg płatnych”',v is not None and 'e\u2011winieta' in v['t'] and v['b']==['Trasa bez dróg płatnych'],v)
        if not (v and v['b']):
            await b.close();t.end();return
        await pg.evaluate("()=>{$('vginfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        k=[await pg.evaluate(CON,'#vginfo'),await pg.evaluate(CON,'#vginfo .vgAv'),await pg.evaluate(CON,'#vginfo a')]
        await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k+=[await pg.evaluate(CON,'#vginfo'),await pg.evaluate(CON,'#vginfo .vgAv'),await pg.evaluate(CON,'#vginfo a')]
        await pg.screenshot(path=f'{OUT}/plan_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('czytelna ramka, przycisk i linki w dzień i w nocy (kontrast ≥ 4,5)',all(x and x>=4.5 for x in k),k)
        n0=len(URLS)
        await pg.evaluate("()=>{$('vginfo').querySelector('.vgAv').click()}")
        for _ in range(60):
            if len(URLS)>n0 and await pg.evaluate("()=>!$('vginfo').textContent"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(300)
        o=await pg.evaluate("()=>({c:$('avToll').checked,o:JSON.parse(localStorage.getItem('opts')||'{}').toll===true,ri:$('rinfo').textContent,vg:$('vginfo').textContent})")
        t('dotknięcie: „Bez dróg płatnych” włączone i zapisane, trasa liczona od nowa z wykluczeniem dróg płatnych – nowa bez notatki',
          o['c'] and o['o'] and any('exclude=' in u and 'toll' in u.split('exclude=')[1].split('&')[0] for u in URLS[n0:]) and o['vg']=='' and 'odcinki płatne' not in o['ri'],(o,URLS[n0:]))
        SC['ign']=True
        v=await plan(pg,'Cel drugi')
        t('opcja włączona, a trasa wciąż z D1 (np. nie ma innej) – notatka bez przycisku',v is not None and 'e\u2011winieta' in v['t'] and v['b']==[],v)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
