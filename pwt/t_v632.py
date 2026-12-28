# Wersja 632: numer obiektu OSM zapamiętany przy miejscach z list, w ulubionych i ostatnich celach (także po ponownym uruchomieniu):
# „Prowadź” na liście „W pobliżu” – w planerze „Cel: …” od razu (bez zapytania), ulubione i ostatnie cele – pigułka godzin w podglądzie
# i napis w planerze; zapis bez numeru, gdy go nie ma (bez pustych pól)
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v632.html');VER=os.environ.get('VER','wersja 632')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
Q=[]
NB=[{'type':'node','id':4243,'lat':A[0]+300/111195,'lon':A[1],'tags':{'amenity':'pharmacy','name':'Apteka z listy','opening_hours':'Mo-Fr 08:00-20:00'}},
    {'type':'way','id':5555,'lat':A[0]+500/111195,'lon':A[1],'center':None,'tags':{'amenity':'fuel','name':'Stacja z listy','opening_hours':'24/7'}}]
NB[1]={'type':'way','id':5555,'center':{'lat':A[0]+500/111195,'lon':A[1]},'tags':{'amenity':'fuel','name':'Stacja z listy','opening_hours':'24/7'}}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:6000' in q and 'charging_station' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':NB}))
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        Q.append(m.group(1)+m.group(2))
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    if 'out tags;' in q and '(id:' in q:   # od wersji 637/640: godziny wielu miejsc jednym zapytaniem
        E=[]
        for typ,ids in re.findall(r'\b(node|way|relation)\(id:([\d,]+)\);',q):
            for i in ids.split(','):Q.append(typ+i);E.append({'type':typ,'id':int(i),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}})
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    await route.fallback()
NOTE="()=>{const e=$('ohinfo');return e?e.textContent.replace(/\\u00a0/g,' '):null}"
PILL="()=>{const e=$('brwOh');return e&&e.style.display!=='none'?e.textContent.replace(/\\u00a0/g,' '):''}"
async def until(pg,js,ms=8000):
    for _ in range(ms//200):
        r=await pg.evaluate(js)
        if r:return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(js)
async def planned(pg):
    for _ in range(80):
        if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>500&&document.querySelector('#altlist .alt'))"):return True
        await pg.wait_for_timeout(250)
    return False
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T10:00')
        # lista „W pobliżu”: numer obiektu przy miejscu (node i way)
        await pg.evaluate("()=>{$('srchfab').click()}")
        await until(pg,"()=>document.querySelectorAll('#srchAlong .ch button').length>0")
        o=await pg.evaluate("()=>nbC&&nbC.L.map(x=>[x.name,x.osm])")
        t('miejsca z listy mają numer obiektu OSM (node → N, way → W)',o and sorted(o)==[['Apteka z listy','N4243'],['Stacja z listy','W5555']],o)
        if not o or not all(x[1] for x in o):   # (poprzednia wersja)
            await b.close();t.end();return
        # „Prowadź” przy aptece – planer „Cel: …” od razu, bez zapytania o godziny
        await pg.evaluate("()=>{[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='pharm').click()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{document.querySelector('#srchAlong .ls>div button').click()}")
        ok=await planned(pg)
        r=await until(pg,NOTE)
        t('„Prowadź” z listy: w planerze „Cel: otwarte do 20:00 …” bez zapytania o godziny',ok and r=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)' and Q==[],(ok,r,Q))
        rec=await pg.evaluate("()=>places.recent[0]")
        t('ostatni cel z numerem obiektu',rec.get('osm')=='N4243',rec)
        await pg.evaluate("()=>{clearRoute();$('pick').style.display='none'}");await pg.wait_for_timeout(300)
        # cel bez numeru – zapis bez pola osm
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(200)
        await pg.evaluate("(b)=>{showSug([{title:'Ulica',sub:'Wrocław',label:'Ulica, Wrocław',lat:b[0],lon:b[1]}],'to');$('sug').firstChild.click()}",list(B))
        await planned(pg)
        raw=await pg.evaluate("()=>JSON.parse(localStorage.getItem('places')).recent[0]")
        t('cel bez numeru – w zapisie bez pola „osm”',raw.get('label')=='Ulica, Wrocław' and 'osm' not in raw,raw)
        # ulubione z podglądu miejsca z wyszukiwarki
        await pg.evaluate("()=>{clearRoute();$('pick').style.display='none'}");await pg.wait_for_timeout(300)
        await pg.evaluate("(b)=>{enterBrowse({title:'Sklep Ulubiony',sub:'',label:'Sklep Ulubiony, Wrocław',lat:b[0],lon:b[1]-.01,osm:'W777'})}",list(B))
        await until(pg,PILL)
        await pg.evaluate("()=>{$('brwFav').click()}");await pg.wait_for_timeout(300)
        f=await pg.evaluate("()=>favs[0]")
        t('„Zapisz to miejsce” – ulubione z numerem obiektu',f.get('title')=='Sklep Ulubiony' and f.get('osm')=='W777',f)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # ponowne uruchomienie – zapis przetrwał
        await pg.reload(wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(600);await fix(pg,A[0],A[1],90,0)
        await at(pg,'2027-01-11T10:00')
        s=await pg.evaluate("()=>({f:favs.find(x=>x.title==='Sklep Ulubiony'),r:places.recent.find(x=>x.label==='Apteka z listy')})")
        t('po ponownym uruchomieniu: ulubione i ostatni cel nadal z numerem obiektu',s['f'] and s['f'].get('osm')=='W777' and s['r'] and s['r'].get('osm')=='N4243',s)
        # ulubione → podgląd z pigułką (zapytanie way(777))
        n0=len(Q)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const e=[...document.querySelectorAll('#srchFavs span')].find(x=>x.textContent.includes('Sklep Ulubiony'));e&&e.click()}")
        r=await until(pg,PILL)
        t('ulubione → podgląd miejsca z pigułką „Otwarte do 20:00”',r=='Otwarte do 20:00' and 'way777' in Q[n0:],(r,Q))
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # ostatni cel → podgląd z pigułką (zapytanie node(4243))
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const e=[...document.querySelectorAll('#srchRec span')].find(x=>x.textContent.includes('Apteka z listy'));e&&e.click()}")
        r=await until(pg,PILL)
        t('ostatni cel → podgląd miejsca z pigułką',r=='Otwarte do 20:00' and 'node4243' in Q,(r,Q))
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # ostatni cel w planerze (przycisk) → napis „Cel: …”
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        c=await pg.evaluate("()=>{const b=[...document.querySelectorAll('#chips button')].find(x=>x.textContent.includes('Apteka z listy'));if(b){b.click();return true}return false}")
        ok=await planned(pg)
        r=await until(pg,NOTE)
        t('ostatni cel z przycisku w planerze – „Cel: otwarte do 20:00 …”',c and ok and r=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)',(c,ok,r))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
