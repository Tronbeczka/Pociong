# Wersja 663: okno „Godziny otwarcia” – „Zadzwoń: +48 71 123 45 67” (link tel:), gdy w OSM jest telefon: miejsca z „W pobliżu” (z odpowiedzi Overpass),
# z wyszukiwarki (numer obiektu – godziny i telefon jednym zapytaniem), cel w planerze; bez telefonu – bez przycisku; przystanek dodany z podglądu
# w czasie jazdy niesie godziny otwarcia
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
from ohdlg import DLG
APP=os.environ.get('APP','/tmp/app/v663.html');VER=os.environ.get('VER','wersja 663')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
TAGS={4242:{'opening_hours':'Mo-Fr 08:00-20:00','contact:phone':'+48 22 111 22 33'},4343:{'opening_hours':'Mo-Fr 08:00-20:00'}}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'amenity=pharmacy' in q and 'around:3000' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':777,'lat':A[0]+500/111195,'lon':A[1],'tags':{'amenity':'pharmacy','name':'Apteka Tel','opening_hours':'24/7','phone':'+48 71 123 45 67'}},
            {'type':'node','id':778,'lat':A[0]+800/111195,'lon':A[1],'tags':{'amenity':'pharmacy','name':'Apteka Bez','opening_hours':'Mo-Su 08:00-22:00','phone':'brak'}}]}))
    m=re.search(r'\bnode\((\d+)\);out tags;',q)
    if m and int(m.group(1)) in TAGS:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':int(m.group(1)),'tags':TAGS[int(m.group(1))]}]}))
    await route.fallback()
TEL="()=>{const a=document.querySelector('#dlgX a.tel');return a?{t:a.textContent,h:a.getAttribute('href')}:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def pill(pg,ms=6000):
    for _ in range(ms//200):
        if await pg.evaluate("()=>$('brwOh').style.display==='flex'"):return True
        await pg.wait_for_timeout(200)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T10:00')
        # „W pobliżu” – telefon z odpowiedzi Overpass
        await pg.evaluate("()=>{nbC=null;$('srchfab').click()}")
        for _ in range(40):
            if await pg.evaluate("()=>!!document.querySelector('#srchAlong .ch button[data-k=pharm]')"):break
            await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{document.querySelector('#srchAlong .ch button[data-k=pharm]').click()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{[...document.querySelectorAll('#srchAlong .ls>div .t')].find(x=>x.querySelector('b').textContent==='Apteka Tel').click()}")
        ok=await pill(pg);await pg.click('#brwOh');await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG);tl=await pg.evaluate(TEL)
        t('„W pobliżu” → podgląd → godziny: „Zadzwoń: +48 71 123 45 67” (tel:+48711234567), źródło „Godziny i telefon z OpenStreetMap …”',ok and tl=={'t':'Zadzwoń: +48 71 123 45 67','h':'tel:+48711234567'} and d and d['src']=='Godziny i telefon z OpenStreetMap – mogą być nieaktualne.',(ok,tl,d and d['src']))
        if not tl:
            await b.close();t.end();return
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{document.querySelector('#srchAlong .ch button[data-k=pharm]').click()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{[...document.querySelectorAll('#srchAlong .ls>div .t')].find(x=>x.querySelector('b').textContent==='Apteka Bez').click()}")
        ok=await pill(pg);await pg.click('#brwOh');await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG);tl=await pg.evaluate(TEL)
        t('telefon „brak” (nie numer) – bez przycisku, źródło „Godziny z OpenStreetMap …”',ok and tl is None and d and d['src']=='Godziny z OpenStreetMap – mogą być nieaktualne.',(ok,tl,d and d['src']))
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # wyszukiwarka – numer obiektu: godziny i telefon jednym zapytaniem
        await pg.evaluate("()=>{enterBrowse({title:'Biuro',sub:'',label:'Biuro, Wrocław',lat:51.11,lon:17.03,osm:'N4242'})}")
        ok=await pill(pg);await pg.click('#brwOh');await pg.wait_for_timeout(300);tl=await pg.evaluate(TEL)
        t('miejsce z wyszukiwarki (N4242): „Zadzwoń: +48 22 111 22 33”',ok and tl=={'t':'Zadzwoń: +48 22 111 22 33','h':'tel:+48221112233'},(ok,tl))
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{enterBrowse({title:'Bez tel',sub:'',label:'Bez tel',lat:51.11,lon:17.03,osm:'N4343'})}")
        ok=await pill(pg);await pg.click('#brwOh');await pg.wait_for_timeout(300);tl=await pg.evaluate(TEL)
        t('bez telefonu w OSM – bez przycisku',ok and tl is None,(ok,tl))
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(400)
        # planer – cel z telefonem
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':'Biuro','sub':'Wrocław','label':'Biuro, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
        for _ in range(60):
            if await pg.evaluate("()=>$('ohinfo').getAttribute('role')==='button'"):break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{$('ohinfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.click('#ohinfo');await pg.wait_for_timeout(300);tl=await pg.evaluate(TEL)
        t('planer: okno godzin celu z „Zadzwoń: +48 22 111 22 33”',tl=={'t':'Zadzwoń: +48 22 111 22 33','h':'tel:+48221112233'},tl)
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        # jazda: przystanek z podglądu – z godzinami
        await pg.evaluate("()=>{$('go').click()}")
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&nav&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{placePick({title:'Apteka Po Drodze',sub:'',label:'Apteka Po Drodze',lat:51.1079+30/111195,lon:17.0385+0.05,oh:'Mo-Su 08:00-20:00',osm:'N5555'})}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#evB button')].find(x=>x.textContent==='Dodaj przystanek');b&&b.click()}")
        for _ in range(40):
            if await pg.evaluate("()=>viaList.length>0&&!rerouting"):break
            await pg.wait_for_timeout(250)
        v=await pg.evaluate("()=>viaList[0]?{oh:viaList[0].oh,osm:viaList[0].osm}:null")
        t('podgląd w czasie jazdy → „Dodaj przystanek”: przystanek z godzinami i numerem obiektu',v=={'oh':'Mo-Su 08:00-20:00','osm':'N5555'},v)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
