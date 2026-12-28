# Wersja 628: planer – godziny otwarcia celu w chwili przyjazdu: „Cel: otwarte do 20:00 (godziny z OpenStreetMap)” (zielone) /
# „Cel: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00 …” (czerwone); godzina wyjazdu z „Więcej opcji” się liczy; cel bez numeru obiektu – nic;
# cel z podglądu miejsca („Prowadź tutaj”) – też; po zakończeniu trasy napis znika; czytelny w dzień i w nocy
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v628.html');VER=os.environ.get('VER','wersja 628')
OUT='/tmp/shots/v628';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km – przejazd ok. 28 min (12 m/s)
Q=[]
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        Q.append(m.group(1)+m.group(2))
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    await route.fallback()
NOTE="()=>{const e=$('ohinfo');return e?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,ic:!!e.querySelector('svg'),d:getComputedStyle(e).display}:null}"
CON="""()=>{const k=$('ohinfo');let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def note(pg,want=True,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(NOTE)
        if r and (bool(r['t'])==want):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(NOTE)
async def pick(pg,it):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",it)
    for _ in range(60):
        if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>19000&&document.querySelector('#altlist .alt'))"):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:20')
        ok=await pick(pg,{'title':'Apteka Testowa','sub':'Wrocław','label':'Apteka Testowa, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
        r=await note(pg)
        t('o 19:20 (przyjazd ok. 19:48): „Cel: otwarte do 20:00 (godziny z OpenStreetMap)” – zielony, z zegarem',ok and Q==['node4242'] and r and r['t']=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)' and r['c']=='on' and r['ic'],(ok,Q,r))
        if not r:   # (poprzednia wersja – dalsze kroki nie mają sensu)
            await b.close();t.end();return
        k=await pg.evaluate(CON);t('dzień: czytelny (kontrast ≥ 4,5)',k>=4.5,k)
        await at(pg,'2027-01-11T19:40');await pg.evaluate("()=>{renderAlts()}")
        r=await note(pg)
        t('o 19:40 (przyjazd ok. 20:08): „Cel: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00 …” (od 636: „Cel: otwarte do 20:00, przyjazd ok. 20:08 – już po zamknięciu …”) – czerwony',
          (r['t']=='Cel: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00 (godziny z OpenStreetMap)' or re.match(r'^Cel: otwarte do 20:00, przyjazd ok\. 20:0\d – już po zamknięciu \(godziny z OpenStreetMap\)$',r['t']) is not None) and r['c']=='off',r)
        await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-12T07:00');renderAlts()}")
        r=await note(pg)
        t('wyjazd jutro o 07:00 (przyjazd 07:28): „… otwarcie o 08:00 …”',r['t']=='Cel: zamknięte, gdy dojedziemy – otwarcie o 08:00 (godziny z OpenStreetMap)',r)
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-12T09:00');renderAlts()}")
        r=await note(pg)
        t('wyjazd jutro o 09:00: „Cel: otwarte do 20:00 …”',r['t']=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)',r)
        t('jedno zapytanie o godziny (z pamięci przy kolejnych odświeżeniach)',Q==['node4242'],Q)
        await pg.evaluate("()=>{planRoute.dt=null;night=true;applyNight();renderAlts()}");await pg.wait_for_timeout(300)
        r=await note(pg);k=await pg.evaluate(CON);t('noc: czytelny (kontrast ≥ 4,5)',r['t']!='' and k>=4.5,(r,k))
        await pg.evaluate("()=>{night=false;applyNight()}")
        # cel bez numeru obiektu – bez napisu
        await pick(pg,{'title':'Ulica Testowa','sub':'Wrocław','label':'Ulica Testowa, Wrocław','lat':B[0],'lon':B[1]-.001})
        r=await note(pg,False,2000)
        t('cel bez numeru obiektu (ulica) – bez napisu',r['t']=='' and r['d']=='none',r)
        # zakończenie trasy czyści napis
        await pick(pg,{'title':'Apteka Testowa','sub':'Wrocław','label':'Apteka Testowa, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
        r=await note(pg)
        await pg.evaluate("()=>{clearRoute()}");await pg.wait_for_timeout(300)
        r2=await pg.evaluate(NOTE)
        t('po zakończeniu trasy napis znika',r['t']!='' and r2['t']=='',(r,r2))
        # z podglądu miejsca – „Prowadź tutaj”
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("(b)=>{enterBrowse({title:'Sklep',sub:'',label:'Sklep, Wrocław',lat:b[0],lon:b[1],osm:'W777'})}",list(B))
        await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{$('brwGo').click()}")
        for _ in range(60):
            if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>19000&&document.querySelector('#altlist .alt'))"):break
            await pg.wait_for_timeout(250)
        r=await note(pg)
        t('cel z podglądu miejsca („Prowadź tutaj”) – napis z godzinami (zapytanie „way(777)”)','way777' in Q and r['t'].startswith('Cel: '),(Q,r))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
