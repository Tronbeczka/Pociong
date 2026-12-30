# Wersja 675: planer – cel (apteka / stacja paliw) zamknięty w chwili przyjazdu: „Czynna wtedy apteka: X – 1,5 km od celu” + „Prowadź tam” (najbliższa celu,
# czynna co najmniej 20 min po przyjeździe; zamknięte i zamykające się zaraz – pominięte); jedno zapytanie na cel; po „Prowadź tam” – nowy cel i trasa;
# cel czynny albo innego rodzaju – bez podpowiedzi
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v675.html');VER=os.environ.get('VER','wersja 675')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
TAGS={4242:{'amenity':'pharmacy','name':'Apteka Cel','opening_hours':'Mo-Fr 08:00-20:00'},4343:{'amenity':'bank','name':'Bank','opening_hours':'Mo-Fr 08:00-17:00'},
      4444:{'amenity':'fuel','name':'Stacja Cel','opening_hours':'Mo-Fr 06:00-20:00'}}
Q={'alt':0}
def el(i,am,nm,d,oh):return {'type':'node','id':i,'lat':B[0]+d/111195,'lon':B[1],'tags':{'amenity':am,'name':nm,'opening_hours':oh}}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\bnode\((\d+)\);out tags;',q)
    if m and int(m.group(1)) in TAGS:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':int(m.group(1)),'tags':TAGS[int(m.group(1))]}]}))
    if 'around:6000' in q and '[opening_hours]' in q:
        Q['alt']+=1
        if 'amenity=pharmacy' in q:E=[el(4242,'pharmacy','Apteka Cel',0,'Mo-Fr 08:00-20:00'),el(501,'pharmacy','Apteka Zamknięta',400,'Mo-Fr 08:00-20:00'),
            el(502,'pharmacy','Apteka Zaraz Zamknie',800,'Mo-Su 08:00-21:40'),el(503,'pharmacy','Apteka Całodobowa',1500,'24/7')]
        else:E=[el(601,'fuel','Orlen Nocny',2500,'24/7')]
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    await route.fallback()
ALT="()=>{const e=$('ohalt');return e&&e.textContent?{t:e.querySelector('span').textContent.replace(/\\u00a0/g,' '),b:(e.querySelector('button')||{}).textContent}:null}"
NOTE="()=>$('ohinfo').textContent.replace(/\\u00a0/g,' ')"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def pick(pg,osm,nm):
    await pg.evaluate("()=>{window.__r0=planRoute.r||null;showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':nm,'sub':'Wrocław','label':nm+', Wrocław','lat':B[0],'lon':B[1],'osm':osm})
    for _ in range(80):
        if await pg.evaluate("(o)=>!!(planRoute.r&&planRoute.r!==window.__r0&&route&&route.len>19000&&F.to.pt&&F.to.pt.osm===o&&document.querySelector('#altlist .alt'))",osm):
            await pg.wait_for_timeout(400);return True
        await pg.wait_for_timeout(250)
    return False
async def waitf(pg,js,f,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(js)
        if f(r):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(js)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T21:00')
        ok=await pick(pg,'N4242','Apteka Cel')
        a=await waitf(pg,ALT,lambda x:x is not None)
        t('apteka zamknięta w chwili przyjazdu (ok. 21:28): „Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu” + „Prowadź tam”',ok and a=={'t':'Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu','b':'Prowadź tam'},(ok,a))
        if not a:
            await b.close();t.end();return
        n0=Q['alt'];await pg.evaluate("()=>{renderAlts()}");await pg.wait_for_timeout(800)
        a2=await pg.evaluate(ALT)
        t('ponowne rysowanie planera – ta sama podpowiedź, bez nowego zapytania',a2==a and Q['alt']==n0,(a2,Q,n0))
        await pg.evaluate("()=>{$('ohalt').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.click('#ohalt button')
        n=await waitf(pg,NOTE,lambda x:x.startswith('Cel: otwarte całą dobę'),10000)
        to=await pg.evaluate("()=>({v:F.to.el.value,osm:F.to.pt&&F.to.pt.osm,oh:F.to.pt&&F.to.pt.oh})")
        pp=await pg.evaluate("()=>window.planPend===true")
        t('„Prowadź tam”: nowy cel (N503, 24/7), trasa do niego, „Cel: otwarte całą dobę …”, bez podpowiedzi; nadal podgląd do „Jedź”',to=={'v':'Apteka Całodobowa','osm':'N503','oh':'24/7'} and n.startswith('Cel: otwarte całą dobę') and await pg.evaluate(ALT) is None and pp,(to,n,pp))
        # cel czynny – bez podpowiedzi
        await at(pg,'2027-01-11T12:00');n1=Q['alt']
        ok=await pick(pg,'N4242','Apteka Cel');await pg.wait_for_timeout(1500)
        a=await pg.evaluate(ALT);n=await pg.evaluate(NOTE)
        t('w południe (czynna) – bez podpowiedzi i bez zapytania o inne',ok and a is None and n.startswith('Cel: otwarte do 20:00') and Q['alt']==n1,(a,n,Q))
        # inny rodzaj miejsca – bez podpowiedzi
        await at(pg,'2027-01-11T21:00')
        ok=await pick(pg,'N4343','Bank');await pg.wait_for_timeout(1500)
        a=await pg.evaluate(ALT);n=await pg.evaluate(NOTE)
        t('bank zamknięty – bez podpowiedzi (tylko apteki i stacje paliw)',ok and a is None and 'zamknięte' in n and Q['alt']==n1,(a,n,Q))
        # stacja paliw
        ok=await pick(pg,'N4444','Stacja Cel')
        a=await waitf(pg,ALT,lambda x:x is not None)
        t('stacja zamknięta: „Czynna wtedy stacja: Orlen Nocny – 2,5 km od celu”',a=={'t':'Czynna wtedy stacja: Orlen Nocny – 2,5 km od celu','b':'Prowadź tam'},a)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
