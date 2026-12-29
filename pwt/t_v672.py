# Wersja 672: „W pobliżu” – kategoria bez miejsc w zasięgu: kafelek „Apteki 0” / „Stacje paliw 0” (ładowarki – przy aucie elektrycznym), „Brak aptek
# w promieniu 3 km.” i „Szukaj dalej – do 15 km” (także bez „Ukryj zamknięte”); po szukaniu – lista albo „Brak … w promieniu 20 km.”; nic w pobliżu – dawny napis i kafelki
import asyncio,sys,os,json,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v672.html');VER=os.environ.get('VER','wersja 672')
A=(51.1079,17.0385)
def el(i,am,nm,d,oh=None):
    t={'amenity':am,'name':nm}
    if oh:t['opening_hours']=oh
    return {'type':'node','id':i,'lat':A[0]+d/111195,'lon':A[1],'tags':t}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:15000' in q and 'amenity=pharmacy' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[el(9101,'pharmacy','D1',5000,'24/7'),el(9102,'pharmacy','D2',8000)]}))
    if 'around:20000' in q and 'amenity=fuel' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[]}))
    await route.fallback()
ST="""()=>{const x=document.querySelector('#srchAlong .ls button.far'),w=document.querySelector('#srchAlong .ls small.wait'),on=document.querySelector('#srchAlong .ch button.on');
  return {ch:[...document.querySelectorAll('#srchAlong .ch button')].map(b=>b.dataset.k+':'+b.querySelector('.n').textContent),far:x?x.textContent:null,w:w?w.textContent:null,on:on?on.dataset.k:null,
    rows:[...document.querySelectorAll('#srchAlong .ls>div .t b')].map(b=>b.textContent)}}"""
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
async def openS(pg):
    await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(350)
async def chip(pg,k):
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(150)
async def waitst(pg,f,ms=8000):
    for _ in range(ms//200):
        s=await pg.evaluate(ST)
        if f(s):return s
        await pg.wait_for_timeout(200)
    return await pg.evaluate(ST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__ovHedge=60000;fuel.ev=false}")
        await pg.evaluate(NB,[['parking','P1',200]])
        await openS(pg);s=await pg.evaluate(ST)
        t('tylko parking w pobliżu: kafelki „Stacje paliw 0”, „Parkingi 1”, „Apteki 0” (bez ładowarek – auto spalinowe), bez napisu „nie ma”',s['ch']==['fuel:0','parking:1','pharm:0'] and s['w'] is None,s)
        if 'pharm:0' not in s['ch']:
            await b.close();t.end();return
        await chip(pg,'pharm');s=await pg.evaluate(ST)
        t('apteki: „Brak aptek w promieniu 3 km.” i „Szukaj dalej – do 15 km” (bez „Ukryj zamknięte”)',s['w']=='Brak aptek w promieniu 3 km.' and s['far']=='Szukaj dalej – do 15 km' and s['rows']==[],s)
        await pg.click('#srchAlong .ls button.far')
        s=await waitst(pg,lambda s:s['rows'])
        t('po szukaniu dalej: D1 (5 km), D2 (8 km), kafelek „Apteki 2”, ta sama kategoria',s['rows']==['D1','D2'] and 'pharm:2' in s['ch'] and s['on']=='pharm' and s['far'] is None,s)
        await chip(pg,'fuel');s=await pg.evaluate(ST)
        t('stacje: „Brak stacji paliw w promieniu 6 km.” i „Szukaj dalej – do 20 km”',s['w']=='Brak stacji paliw w promieniu 6 km.' and s['far']=='Szukaj dalej – do 20 km',s)
        await pg.click('#srchAlong .ls button.far')
        s=await waitst(pg,lambda s:s['w']=='Brak stacji paliw w promieniu 20 km.')
        t('dalej też nic: „Brak stacji paliw w promieniu 20 km.”, bez przycisku',s['w']=='Brak stacji paliw w promieniu 20 km.' and s['far'] is None and s['on']=='fuel',s)
        # auto elektryczne – kafelek ładowarek
        await pg.evaluate("()=>{fuel.ev=true}");await pg.evaluate(NB,[['parking','P1',200]]);await openS(pg);s=await pg.evaluate(ST)
        t('auto elektryczne: także „Ładowarki 0”',s['ch']==['fuel:0','charge:0','parking:1','pharm:0'],s)
        await pg.evaluate("()=>{fuel.ev=false}")
        # nic w pobliżu
        await pg.evaluate(NB,[]);await openS(pg);s=await pg.evaluate(ST)
        t('nic w pobliżu: dawny napis „W pobliżu nie ma …” i kafelki stacji i aptek z „Szukaj dalej”',s['w']=='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.' and s['ch']==['fuel:0','pharm:0'],s)
        # wyszukiwarka: „apteka” – skrót także przy pustej kategorii
        await pg.fill('#srchIn','apteka');await pg.wait_for_timeout(150)
        c=await pg.evaluate("()=>{const b=document.querySelector('#srchCat button');return b?b.querySelector('b').textContent:null}")
        t('wyszukiwarka „apteka” przy pustej kategorii – skrót „Apteki w pobliżu” (tam „Szukaj dalej”)',c=='Apteki w pobliżu',c)
        await pg.evaluate("()=>{$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
