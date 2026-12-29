# Wersja 655: święto, a godziny z OSM bez reguły na święta (PH): w podglądzie miejsca szara pigułka „Dziś święto – w inne piątki 08:00–20:00” (dotknięcie – tydzień),
# w planerze „Cel: przyjazd w święto – w inne piątki 08:00–20:00 (godziny z OpenStreetMap)”; z regułą PH i w zwykłe dni – bez zmian
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
from ohdlg import DLG,rows,CON
APP=os.environ.get('APP','/tmp/app/v655.html');VER=os.environ.get('VER','wersja 655')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km – ok. 28 min
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Sa 08:00-20:00'}}]}))
    await route.fallback()
PILL="()=>{const e=$('brwOh');return e&&e.style.display!=='none'?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className}:null}"
NOTE="()=>{const e=$('ohinfo');return e?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,role:e.getAttribute('role')}:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def browse(pg,nm,oh):
    await pg.evaluate("()=>{if(window.browse)$('brwBack').click()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(a)=>{enterBrowse({title:a[0],sub:'',label:a[0],lat:51.11,lon:17.03,oh:a[1]})}",[nm,oh]);await pg.wait_for_timeout(600)
    return await pg.evaluate(PILL)
async def note(pg,want=True,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(NOTE)
        if r and (bool(r['t'])==want):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(NOTE)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-01T10:00')
        r=await browse(pg,'Sklep','Mo-Sa 08:00-20:00')
        t('1 stycznia, „Mo-Sa 08:00-20:00”: szara pigułka „Dziś święto – w inne piątki 08:00–20:00”',r=={'t':'Dziś święto – w inne piątki 08:00–20:00','c':'unk'},r)
        if not r:
            await b.close();t.end();return
        c=await pg.evaluate("()=>{const k=$('brwOh'),P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);const a=Y(P(getComputedStyle(k).color)),b=Y(P(getComputedStyle(k).backgroundColor));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}")
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(150)
        cn=await pg.evaluate("()=>{const k=$('brwOh'),P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);const a=Y(P(getComputedStyle(k).color)),b=Y(P(getComputedStyle(k).backgroundColor));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}")
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(150)
        t('kontrast szarej pigułki ≥ 4,5 w dzień i w nocy',c>=4.5 and cn>=4.5,(c,cn))
        await pg.click('#brwOh');await pg.wait_for_timeout(300);d=await pg.evaluate(DLG);L=rows(d)
        t('dotknięcie – tydzień: „Piątek, 1 stycznia [dziś|święto]: 08:00–20:00 {w święto może być inaczej}”',L[:1]==['Piątek, 1 stycznia [dziś|święto]: 08:00–20:00 {w święto może być inaczej}'],L)
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        r=await browse(pg,'Sklep PH','Mo-Sa 08:00-20:00; PH off')
        t('z regułą PH – bez zmian: „Zamknięte – otwarcie jutro o 08:00” (czerwona)',r=={'t':'Zamknięte – otwarcie jutro o 08:00','c':'off'},r)
        await at(pg,'2027-01-06T10:00')
        r=await browse(pg,'Targ','Sa 09:00-14:00')
        t('6 stycznia (środa), czynne tylko w soboty: „Dziś święto – w inne środy zamknięte”',r=={'t':'Dziś święto – w inne środy zamknięte','c':'unk'},r)
        await at(pg,'2027-01-11T10:00')
        r=await browse(pg,'Biuro','Mo-Fr 08:00-16:00 "po umówieniu"')
        t('zwykły dzień, godziny z komentarzem (niepewne) – bez pigułki jak dotąd',r is None,r)
        r=await browse(pg,'Sklep','Mo-Sa 08:00-20:00')
        t('zwykły dzień – bez zmian: „Otwarte do 20:00”',r=={'t':'Otwarte do 20:00','c':'on'},r)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # planer: przyjazd w święto
        await at(pg,'2026-12-31T20:00')
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':'Market','sub':'Wrocław','label':'Market, Wrocław','lat':B[0],'lon':B[1],'osm':'N4343'})
        for _ in range(60):
            if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>19000&&document.querySelector('#altlist .alt'))"):break
            await pg.wait_for_timeout(250)
        r=await note(pg)
        t('wyjazd 31 grudnia 20:00 (zwykły dzień) – bez zmian: „Cel: otwarte do 20:00, przyjazd ok. … – już po zamknięciu …” albo „zamknięte, gdy dojedziemy …”',r and r['c']=='off' and r['t'].startswith('Cel: '),r)
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-01T09:00');renderAlts()}")
        for _ in range(30):
            r=await note(pg)
            if r and 'święto' in r['t']:break
            await pg.wait_for_timeout(200)
        t('wyjazd 1 stycznia 9:00: „Cel: przyjazd w święto – w inne piątki 08:00–20:00 (godziny z OpenStreetMap)” – szary, przycisk',r=={'t':'Cel: przyjazd w święto – w inne piątki 08:00–20:00 (godziny z OpenStreetMap)','c':'unk','role':'button'},r)
        await pg.evaluate("()=>{$('ohinfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.click('#ohinfo');await pg.wait_for_timeout(300);d=await pg.evaluate(DLG);L=rows(d)
        fr=[x for x in L if x.startswith('Piątek')]
        t('tydzień: „Piątek, 1 stycznia [jutro|święto|przyjazd ok. 09:2x]: 08:00–20:00 {w święto może być inaczej}”',len(fr)==1 and re.match(r'^Piątek, 1 stycznia \[jutro\|święto\|przyjazd ok\. 09:2\d\]: 08:00–20:00 \{w święto może być inaczej\}$',fr[0]) is not None,L)
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        c=await pg.evaluate(CON,'#ohinfo span')
        t('kontrast szarego napisu w planerze ≥ 4,5',c and c[0][1]>=4.5,c)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
