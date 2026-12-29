# Wersja 657: planer z zaplanowaną godziną wyjazdu – cel zamknie się przed przyjazdem: „Cel: otwarte do 20:00, przyjazd ok. 20:18 – już po zamknięciu;
# wyjazd do ok. 19:22, by zdążyć przed zamknięciem (godziny z OpenStreetMap)” (zamknięcie − czas jazdy − 10 min); gdy ta godzina już minęła – bez dopisku
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v657.html');VER=os.environ.get('VER','wersja 657')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km – ok. 28 min
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    await route.fallback()
NOTE="()=>{const e=$('ohinfo');return e?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className}:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def note(pg,f,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(NOTE)
        if r and f(r['t']):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(NOTE)
async def dep(pg,iso):
    await pg.evaluate("(t)=>{planRoute.dt=t?new Date(t):null;renderAlts()}",iso);await pg.wait_for_timeout(300)
async def lat(pg,close):return await pg.evaluate("(c)=>hmR(new Date(c).getTime()-planRoute.r.duration*1000-6e5)",close)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:00')
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':'Apteka Testowa','sub':'Wrocław','label':'Apteka Testowa, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>19000&&document.querySelector('#altlist .alt'))"):ok=True;break
            await pg.wait_for_timeout(250)
        r=await note(pg,lambda x:x.startswith('Cel:'))
        t('wyjazd teraz (19:00), przyjazd przed zamknięciem – bez zmian: „Cel: otwarte do 20:00 (godziny z OpenStreetMap)”',ok and r and r['t']=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)',r)
        await dep(pg,'2027-01-11T19:50');L=await lat(pg,'2027-01-11T20:00')
        r=await note(pg,lambda x:'po zamknięciu' in x)
        exp=re.compile(r'^Cel: otwarte do 20:00, przyjazd ok\. 20:1\d – już po zamknięciu; wyjazd do ok\. '+L+r', by zdążyć przed zamknięciem \(godziny z OpenStreetMap\)$')
        t(f'wyjazd 19:50 (przyjazd ok. 20:18): dopisek „wyjazd do ok. {L}, by zdążyć przed zamknięciem” – czerwony',r and exp.match(r['t']) is not None and r['c']=='off' and L in ('19:21','19:22','19:23'),(L,r))
        await at(pg,'2027-01-11T19:30');await dep(pg,'2027-01-11T19:40')
        r=await note(pg,lambda x:'po zamknięciu' in x)
        t('teraz 19:30, wyjazd 19:40 – godzina „do ok. 19:22” już minęła: bez dopisku',r and re.match(r'^Cel: otwarte do 20:00, przyjazd ok\. 20:0\d – już po zamknięciu \(godziny z OpenStreetMap\)$',r['t']) is not None,r)
        await dep(pg,'2027-01-16T13:45');L=await lat(pg,'2027-01-16T14:00')
        r=await note(pg,lambda x:'po zamknięciu' in x and 'otwarte do 14:00' in x)
        t(f'sobota, wyjazd 13:45 (zamknięcie 14:00): „Cel: otwarte do 14:00, przyjazd ok. 14:1x – już po zamknięciu; wyjazd do ok. {L}, …”',r and re.match(r'^Cel: otwarte do 14:00, przyjazd ok\. 14:1\d – już po zamknięciu; wyjazd do ok\. '+L+r', by zdążyć przed zamknięciem \(godziny z OpenStreetMap\)$',r['t']) is not None,(L,r))
        await dep(pg,'2027-01-12T07:00')
        r=await note(pg,lambda x:'otwarcie' in x)
        t('wyjazd 7:00 (przyjazd przed otwarciem) – bez zmian: „Cel: zamknięte, gdy dojedziemy – otwarcie o 08:00 …”',r and r['t']=='Cel: zamknięte, gdy dojedziemy – otwarcie o 08:00 (godziny z OpenStreetMap)',r)
        await dep(pg,None)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
