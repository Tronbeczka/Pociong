# Wersja 381: głos – zmęczenie i przerwa (MOP / stacja po drodze, bez trasy – stacja w pobliżu), „dodaj przystanek na stacji”,
# „zatrzymaj się na MOP-ie”, „przystanek w Oławie” bez „dodaj”, „stacja po drodze”, „stacja ładowania po drodze”
import asyncio,sys,os,json,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v381.html');VER=os.environ.get('VER','wersja 381')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent)}:null"
PH=[]
async def photon(route):
    PH.append(route.request.url)
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[]}))
async def say(pg,txt,wait=700):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def settle(pg,cond,ms=12000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
Z='Zmęczenie za kierownicą jest groźne – zrób przerwę w bezpiecznym miejscu.'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # --- bez trasy: stacja w pobliżu
        await pg.evaluate("()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:[{id:6,kind:'fuel',lat:last.lat-900/111195,lon:last.lon,name:'Orlen'}]}}")
        sp,q=await say(pg,'Jestem zmęczony')
        t('„jestem zmęczony” bez trasy: ostrzeżenie i najbliższa stacja w pobliżu (z „Prowadź”)',sp==[Z+' Najbliższa stacja paliw: Orlen, 900 metrów stąd.'] and q and q['b'][:1]==['Prowadź'],(sp,q))
        sp,q=await say(pg,'przerwa')
        t('„przerwa” (bez zmęczenia) – sama stacja',sp==['Najbliższa stacja paliw: Orlen, 900 metrów stąd.'],sp)
        await pg.evaluate("()=>{nbC.L=[]}")
        sp,q=await say(pg,'chcę zrobić przerwę')
        t('bez stacji w pobliżu – „Zatrzymaj się w bezpiecznym miejscu.”',sp==['Zatrzymaj się w bezpiecznym miejscu.'],sp)
        sp,q=await say(pg,'chce mi się spać')
        t('„chce mi się spać” bez stacji – samo ostrzeżenie',sp==[Z],sp)
        # --- z trasą
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav&&dist(endPt.lat,endPt.lon,51.03,16.77)<300",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        POI="()=>{const al=route.along||0,a=routeAt(route,al+2000),m=routeAt(route,al+5000),c=routeAt(route,al+3000);poi=[{id:7,kind:'fuel',lat:a[0],lon:a[1],name:'Orlen'},{id:8,kind:'mop',lat:m[0],lon:m[1],name:'MOP Kąty'},{id:9,kind:'charge',lat:c[0],lon:c[1],name:'GreenWay'}]}"
        await pg.evaluate(POI)
        sp,q=await say(pg,'jestem zmęczona')
        t('„jestem zmęczona” z trasą: ostrzeżenie i MOP na trasie',len(sp)==1 and sp[0].startswith(Z+' Najbliższy MOP na trasie: MOP Kąty, za ') and q and q['t1']=='MOP po drodze' and q['b']==['Dodaj przystanek','Więcej'],(sp,q))
        await pg.evaluate("()=>{poi=poi.filter(o=>o.kind!=='mop')}")
        sp,q=await say(pg,'zróbmy przerwę')
        t('bez MOP-u: stacja paliw na trasie (bez ostrzeżenia)',sp==['Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.'] and q and q['t1']=='Stacja paliw po drodze',(sp,q))
        sp,q=await say(pg,'stacja po drodze')
        t('„stacja po drodze” – stacja paliw na trasie (dotąd „Nie rozumiem”)',sp==['Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.'],sp)
        sp,q=await say(pg,'stacja ładowania po drodze')
        t('„stacja ładowania po drodze” – ładowarka',sp==['Najbliższa ładowarka na trasie: GreenWay, za 3 kilometry.'],sp)
        n0=len(PH)
        sp,q=await say(pg,'dodaj przystanek na stacji',900)
        t('„dodaj przystanek na stacji” – przystanek na najbliższej stacji, bez szukania adresu „stacji”',sp[:1]==['Dodaję przystanek: Orlen, za 2 kilometry.'] and len(PH)==n0,(sp,PH[n0:]))
        ok=await settle(pg,"()=>viaList.some(v=>v.label==='Orlen')&&!rerouting",30000)
        t('… Orlen na trasie, cel bez zmian',ok and await pg.evaluate("()=>dist(endPt.lat,endPt.lon,51.03,16.77)<300"))
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(300)
        await pg.evaluate(POI)
        sp,q=await say(pg,'Jestem zmęczony, zatrzymaj się na MOP-ie',900)
        t('„jestem zmęczony, zatrzymaj się na MOP-ie” – ostrzeżenie i od razu przystanek na MOP-ie',len(sp)>=1 and sp[0].startswith(Z+' Dodaję przystanek: MOP Kąty, za '),sp)
        ok=await settle(pg,"()=>viaList.some(v=>v.label==='MOP Kąty')&&!rerouting",30000)
        t('… MOP na trasie',ok)
        n0=len(PH)
        sp,q=await say(pg,'przystanek w Oławie',1500)
        qs=[urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get('q',[''])[0] for u in PH[n0:]]
        t('„przystanek w Oławie” – szukanie „Oławie” jak przy „dodaj przystanek”',sp==['Nie znaleziono takiego miejsca'] and [x.lower() for x in qs[:1]]==['oławie'],(sp,qs))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
