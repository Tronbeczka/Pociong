# Wersja 656: „W pobliżu” z włączonym „Ukryj zamknięte”: gdy w kategorii zostało mniej niż 3 miejsca – przycisk „Szukaj dalej – do 15 km” (apteki)
# / „do 20 km” (stacje, ładowarki); jedno zapytanie w większym promieniu, wyniki dopisane bez powtórzeń, ta sama kategoria; komunikat z promieniem; błąd sieci
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v656.html');VER=os.environ.get('VER','wersja 656')
A=(51.1079,17.0385)
Q=[]
def el(i,am,nm,d,oh=None):
    t={'amenity':am,'name':nm}
    if oh:t['opening_hours']=oh
    return {'type':'node','id':i,'lat':A[0]+d/111195,'lon':A[1],'tags':t}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:15000' in q and 'amenity=pharmacy' in q:
        Q.append('pharm')
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[el(9000,'pharmacy','Z1',300,'Mo-Sa 08:00-20:00'),el(9101,'pharmacy','D1',5000,'24/7'),el(9102,'pharmacy','D2',8000,'Mo-Su 08:00-23:00'),el(9103,'pharmacy','D3',10000,'Mo-Fr 08:00-18:00')]}))
    if 'around:20000' in q and 'amenity=fuel' in q:
        Q.append('fuel');return await route.fulfill(status=500,body='err')
    if 'around:20000' in q and 'amenity=charging_station' in q:
        Q.append('charge')
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[el(9201,'charging_station','C2',12000,'Mo-Fr 08:00-18:00')]}))
    await route.fallback()
ROWS="()=>[...document.querySelectorAll('#srchAlong .ls>div .t b')].map(b=>b.textContent)"
ST="""()=>{const x=document.querySelector('#srchAlong .ls button.far'),on=document.querySelector('#srchAlong .ch button.on'),w=document.querySelector('#srchAlong .ls small.wait');
  return {far:x?{t:x.textContent,d:x.disabled}:null,on:on?on.dataset.k:null,n:Object.fromEntries([...document.querySelectorAll('#srchAlong .ch button')].map(b=>[b.dataset.k,b.querySelector('.n').textContent])),w:w?w.textContent:null,
    hs:(document.querySelector('#srchAlong b.h button.hs')||{getAttribute:()=>null}).getAttribute('aria-pressed')}}"""
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map(x=>({id:x[0],kind:x[1],name:x[2],lat:last.lat+x[3]/111195,lon:last.lon,oh:x[4]||undefined,osm:'N'+x[0]}))}}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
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
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__ovHedge=60000}")   # bez równoległego pytania drugiego serwera (porządek w licznikach zapytań)
        await at(pg,'2027-01-11T22:00')
        C='Mo-Sa 08:00-20:00'
        await pg.evaluate(NB,[[9000,'pharm','Z1',300,C],[9001,'pharm','Z2',700,C],[9002,'pharm','O1',1500,'24/7'],[9003,'fuel','F1',900,'Mo-Fr 06:00-20:00'],[9004,'charge','C1',600,C],[9005,'parking','P1',200]])
        await openS(pg);await chip(pg,'pharm');s=await pg.evaluate(ST)
        t('bez „Ukryj zamknięte” – bez „Szukaj dalej”',s['far'] is None and s['hs']=='false',s)
        await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(200)
        s=await pg.evaluate(ST);r=await pg.evaluate(ROWS)
        t('włączone „Ukryj zamknięte”, apteki: jedna czynna (O1) i przycisk „Szukaj dalej – do 15 km”',r==['O1'] and s['far'] is not None and s['far']['t']=='Szukaj dalej – do 15 km' and not s['far']['d'],(r,s))
        if not s['far']:
            await b.close();t.end();return
        await pg.click('#srchAlong .ls button.far')
        s=await waitst(pg,lambda s:s['far'] is None)
        r=await pg.evaluate(ROWS)
        t('po szukaniu dalej: czynne w kolejności odległości (O1, D1 5 km, D2 8 km), zamknięta D3 ukryta, Z1 bez powtórzenia',r==['O1','D1','D2'] and Q.count('pharm')==1,(r,Q))
        t('ta sama kategoria, liczba 3, przycisku już nie ma',s['on']=='pharm' and s['n'].get('pharm')=='3' and s['far'] is None and s['hs']=='true',s)
        n=await pg.evaluate("()=>nbC.L.filter(o=>o.kind==='pharm').map(o=>o.name).sort()")
        t('wyniki dopisane do listy „W pobliżu” bez powtórzeń',n==['D1','D2','D3','O1','Z1','Z2'],n)
        await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(200)
        r=await pg.evaluate(ROWS);s=await pg.evaluate(ST)
        t('wyłączone „Ukryj zamknięte”: wszystkie apteki (także dalsze) wg odległości, bez przycisku',r==['Z1','Z2','O1','D1','D2','D3'] and s['far'] is None,(r,s))
        # stacje: błąd sieci
        await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(200)
        await chip(pg,'fuel');s=await pg.evaluate(ST);r=await pg.evaluate(ROWS)
        t('stacje: żadna czynna – komunikat „w pobliżu” i „Szukaj dalej – do 20 km”',r==[] and s['w']=='Brak czynnych teraz – wszystkie w pobliżu są zamknięte (godziny z OpenStreetMap).' and s['far'] and s['far']['t']=='Szukaj dalej – do 20 km',(r,s))
        await pg.click('#srchAlong .ls button.far')
        s=await waitst(pg,lambda s:s['far'] and not s['far']['d'] and 'Nie udało' in s['far']['t'])
        t('błąd serwera: „Nie udało się – spróbuj jeszcze raz” (przycisk znów aktywny)',s['far'] and s['far']['t']=='Nie udało się – spróbuj jeszcze raz' and not s['far']['d'] and Q.count('fuel')>=1,(s,Q))
        # ładowarki: dalej też tylko zamknięte – komunikat z promieniem
        await chip(pg,'charge');await pg.click('#srchAlong .ls button.far')
        s=await waitst(pg,lambda s:s['far'] is None and s['w'] is not None and '20 km' in s['w'])
        t('ładowarki: dalej też zamknięte – „Brak czynnych teraz – wszystkie do 20 km są zamknięte …”, bez przycisku',s['w']=='Brak czynnych teraz – wszystkie do 20 km są zamknięte (godziny z OpenStreetMap).' and s['far'] is None and s['on']=='charge',s)
        # parkingi (bez godzin) – nigdy przycisku
        await chip(pg,'parking');s=await pg.evaluate(ST)
        t('parkingi – bez „Szukaj dalej”',s['far'] is None,s)
        await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
