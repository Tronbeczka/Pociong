# Wersja 626: „najbliższe” miejsce z pominięciem zamkniętych (godziny otwarcia z OSM) – stacje w pobliżu (teraz) i po drodze (w chwili dojazdu),
# parking przy celu (w chwili przyjazdu), apteka (teraz; szpital – bez zmian), „Zatankuj: …” przy małym zasięgu; stan w komunikacie na ekranie;
# nieznane godziny – jak czynne; wszystkie zamknięte – najbliższe z uwagą „może być … zamknięta”; godziny aptek z odpowiedzi Overpass
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v626.html');VER=os.environ.get('VER','wersja 626')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
SEEN={'ph':0}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'amenity=pharmacy' in q:
        SEEN['ph']+=1
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':990101,'lat':A[0]+.002,'lon':A[1],'tags':{'amenity':'pharmacy','name':'Apteka OSM','opening_hours':'Mo-Fr 08:00-20:00'}}]}))
    await route.fallback()
TOAST="()=>({t1:$('evT1').textContent,t2:$('evT2').textContent.replace(/\\u00a0/g,' ')})"
def nb(L):return "()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:"+json.dumps(L)+"}}"
def o(id,kind,name,dn,oh=None):
    x={'id':id,'kind':kind,'name':name,'lat':A[0]+dn/111195,'lon':A[1]}
    if oh:x['oh']=oh
    return x
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        has=await pg.evaluate("()=>typeof ohPick==='function'")
        t('wybór według godzin otwarcia w aplikacji',has)
        await pg.evaluate("()=>{window.__go=[];nbGo=(o,nm)=>{window.__go.push(nm)};voiceGo=()=>{};pdAddStop=(o,nm)=>{window.__go.push('stop:'+nm)};parkGo=o=>{window.__go.push('park:'+o.name)}}")
        await at(pg,'2027-01-11T22:30')
        # --- w pobliżu (bez trasy), teraz 22:30 ---
        await pg.evaluate(nb([o('f1','fuel','Stacja Bliska',300,'Mo-Su 06:00-22:00'),o('f2','fuel','Stacja Dalsza',600)]))
        r=await pg.evaluate("()=>pdVoice('fuel')");q=await pg.evaluate(TOAST)
        t('w pobliżu: bliższa zamknięta – „Najbliższa czynna stacja paliw: Stacja Dalsza, 600 metrów stąd.” (nieznane godziny – jak czynna)',r=='Najbliższa czynna stacja paliw: Stacja Dalsza, 600 metrów stąd.' and q['t2']=='Stacja Dalsza · 600 m stąd',(r,q))
        await pg.evaluate(nb([o('f1','fuel','Stacja Bliska',300,'Mo-Su 06:00-22:00'),o('f2','fuel','Stacja Dalsza',600,'24/7')]))
        r=await pg.evaluate("()=>pdVoice('fuel')");q=await pg.evaluate(TOAST)
        t('komunikat ze stanem: „Stacja Dalsza · 600 m stąd · otwarte całą dobę”',q['t2']=='Stacja Dalsza · 600 m stąd · otwarte całą dobę',q)
        r=await pg.evaluate("()=>pdGoVoice('fuel')");g=await pg.evaluate("()=>window.__go.slice(-1)")
        t('„jedź do najbliższej stacji”: prowadzi do czynnej, „Bliższe stacje są teraz zamknięte.”',g==['Stacja Dalsza'] and r=='Wyznaczam trasę: Stacja Dalsza, 600 metrów stąd. Bliższe stacje są teraz zamknięte.',(r,g))
        await pg.evaluate(nb([o('f1','fuel','Stacja Bliska',300,'Mo-Su 06:00-22:00'),o('f2','fuel','Stacja Dalsza',600,'Mo-Fr 08:00-16:00')]))
        r=await pg.evaluate("()=>pdVoice('fuel')");q=await pg.evaluate(TOAST)
        t('wszystkie zamknięte – najbliższa z uwagą „Teraz może być zamknięta.”, na ekranie „zamknięte – otwarcie jutro o 06:00”',r=='Najbliższa stacja paliw: Stacja Bliska, 300 metrów stąd. Teraz może być zamknięta.' and q['t2']=='Stacja Bliska · 300 m stąd · zamknięte – otwarcie jutro o 06:00',(r,q))
        await pg.evaluate(nb([o('f1','fuel','Stacja Bliska',300),o('f2','fuel','Stacja Dalsza',600,'24/7')]))
        r=await pg.evaluate("()=>pdVoice('fuel')")
        t('bez godzin przy najbliższej – jak dotąd „Najbliższa stacja paliw: Stacja Bliska…”',r=='Najbliższa stacja paliw: Stacja Bliska, 300 metrów stąd.',r)
        # --- apteka i szpital ---
        await pg.evaluate("(L)=>{nb2C.pharm={lat:last.lat,lon:last.lon,at:Date.now(),L}}",[o('a1','pharm','Apteka Bliska',200,'Mo-Fr 08:00-20:00'),o('a2','pharm','Apteka Całodobowa',900,'24/7')])
        r=await pg.evaluate("()=>nb2Voice('pharm')");q=await pg.evaluate(TOAST)
        t('apteka o 22:30: „Najbliższa czynna apteka: Apteka Całodobowa…”, na ekranie „otwarte całą dobę”',r=='Najbliższa czynna apteka: Apteka Całodobowa, 900 metrów stąd.' and q['t2']=='Apteka Całodobowa · 900 m stąd · otwarte całą dobę',(r,q))
        r=await pg.evaluate("()=>nb2Voice('pharm',true)");g=await pg.evaluate("()=>window.__go.slice(-1)")
        t('„jedź do apteki”: do czynnej, „Bliższe apteki są teraz zamknięte.”',g==['Apteka Całodobowa'] and r.endswith(' Bliższe apteki są teraz zamknięte.'),(r,g))
        await pg.evaluate("(L)=>{nb2C.hosp={lat:last.lat,lon:last.lon,at:Date.now(),L}}",[o('h1','hosp','Szpital Bliski',500,'Mo-Fr 07:00-15:00'),o('h2','hosp','Szpital Dalszy',3000,'24/7')])
        r=await pg.evaluate("()=>nb2Voice('hosp')")
        t('szpital – bez zmian (najbliższy; godziny w OSM to zwykle przychodnia)',r.startswith('Najbliższy szpital: Szpital Bliski, '),r)
        await pg.evaluate("()=>{delete nb2C.pharm}")
        r=await pg.evaluate("()=>nb2Voice('pharm')");L=await pg.evaluate("()=>nb2C.pharm&&nb2C.pharm.L.map(x=>x.oh)")
        t('godziny aptek z odpowiedzi Overpass',SEEN['ph']>0 and L==['Mo-Fr 08:00-20:00'] and r.endswith(' Teraz może być zamknięta.'),(SEEN,L,r))
        # --- z trasą: po drodze (w chwili dojazdu) ---
        await at(pg,'2027-01-11T12:00')
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        for _ in range(40):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("""()=>{try{$('pick').style.display='none'}catch(e){};const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='parking'&&x.kind!=='charge');
          poi.push(Object.assign({id:'s6',kind:'fuel',name:'S6',oh:'Mo-Su 06:00-22:00'},mk(A+6000,30)));
          poi.push(Object.assign({id:'s9',kind:'fuel',name:'S9',oh:'24/7'},mk(A+9000,30)));
          poi.push(Object.assign({id:'s12',kind:'fuel',name:'S12',oh:'Mo-Su 06:00-22:00'},mk(A+12000,30)));
          poi.push({id:'p1',kind:'parking',name:'P1',oh:'Mo-Sa 08:30-22:00',lat:endPt.lat+100/111195,lon:endPt.lon});
          poi.push({id:'p2',kind:'parking',name:'P2',lat:endPt.lat+300/111195,lon:endPt.lon})}""")
        await at(pg,'2027-01-11T21:50')
        r=await pg.evaluate("()=>pdVoice('fuel')")
        t('po drodze o 21:50: S6 czynna w chwili dojazdu (21:58) – „Najbliższa stacja paliw na trasie: S6…”',r.startswith('Najbliższa stacja paliw na trasie: S6, za ') and 'zamkni' not in r,r)
        await at(pg,'2027-01-11T21:55')
        r=await pg.evaluate("()=>pdVoice('fuel')");q=await pg.evaluate(TOAST)
        t('o 21:55 (S6 zamknięta, gdy dojedziemy o 22:03): „Najbliższa czynna stacja paliw na trasie: S9…”, na ekranie „otwarte całą dobę”',r.startswith('Najbliższa czynna stacja paliw na trasie: S9, za ') and q['t2']=='S9 · za 9,0 km · otwarte całą dobę',(r,q))
        r=await pg.evaluate("()=>pdGoVoice('fuel')");g=await pg.evaluate("()=>window.__go.slice(-1)")
        t('„jedź do stacji” z trasą: przystanek S9, „Bliższe stacje będą wtedy zamknięte.”',g==['stop:S9'] and r.startswith('Dodaję przystanek: S9, za ') and r.endswith(' Bliższe stacje będą wtedy zamknięte.'),(r,g))
        r=await pg.evaluate("()=>pdVoice('parking')");q=await pg.evaluate(TOAST)
        t('parking przy celu: P1 zamknięty przy przyjeździe – „Najbliższy czynny parking przy celu: P2…”',r.startswith('Najbliższy czynny parking przy celu: P2, ') and q['t2'].startswith('P2 · '),(r,q))
        r=await pg.evaluate("()=>pdGoVoice('parking')");g=await pg.evaluate("()=>window.__go.slice(-1)")
        t('„prowadź na parking”: P2, „Bliższe parkingi będą wtedy zamknięte.”',g==['park:P2'] and r.endswith(' Bliższe parkingi będą wtedy zamknięte.'),(r,g))
        # zasięg paliwa: 25 km, do celu 20 km – „Zatankuj”: najdalsza w zasięgu (do 15 km), która będzie czynna
        r=await pg.evaluate("()=>{fuel.cap=50;fuel.cons=10;fuel.lvl=5;fuel.ev=false;const a=fuelAdvice();return a&&a.best&&a.best.name}")
        t('„Zatankuj: …” – S9 (S12 w zasięgu, ale zamknięta, gdy dojedziemy)',r=='S9',r)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
