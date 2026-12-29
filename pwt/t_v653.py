# Wersja 653: planer – napis „Cel: otwarte do …” jest przyciskiem (strzałka, Enter z klawiatury): godziny celu w całym tygodniu,
# dzień przyjazdu z dopiskiem „przyjazd ok. HH:MM” (także przy wyjeździe za kilka dni); treść napisu bez zmian; cel bez godzin – bez przycisku
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
from ohdlg import DLG,rows,LAY,CON
APP=os.environ.get('APP','/tmp/app/v653.html');VER=os.environ.get('VER','wersja 653')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km – ok. 28 min
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    await route.fallback()
NOTE="()=>{const e=$('ohinfo');return e?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,role:e.getAttribute('role'),ti:e.getAttribute('tabindex'),ch:!!e.querySelector('svg.ch'),cur:getComputedStyle(e).cursor}:null}"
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
        t('napis bez zmian: „Cel: otwarte do 20:00 (godziny z OpenStreetMap)”',ok and r and r['t']=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)' and r['c']=='on',(ok,r))
        t('napis to przycisk: rola, Tab, strzałka, kursor',r and r['role']=='button' and r['ti']=='0' and r['ch'] and r['cur']=='pointer',r)
        if not (r and r['role']=='button'):
            await b.close();t.end();return
        await pg.evaluate("()=>{$('ohinfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.click('#ohinfo');await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG);arr=await pg.evaluate("()=>hmR(nowT()*1000+planRoute.r.duration*1000)")
        exp=[f'Poniedziałek [dziś|przyjazd ok. {arr}]: 08:00–20:00','Wtorek [jutro]: 08:00–20:00','Środa: 08:00–20:00','Czwartek: 08:00–20:00','Piątek: 08:00–20:00','Sobota: 09:00–14:00','Niedziela: zamknięte']
        t('dotknięcie: okno „Godziny otwarcia” z nazwą celu, dziś z godziną przyjazdu',d is not None and d['t']=='Godziny otwarcia' and d['p']=='Apteka Testowa' and rows(d)==exp,(rows(d),arr))
        cl=[x['c'] for x in (d or {}).get('L',[])]
        t('dziś (dzień przyjazdu) wyróżniony',cl[:1]==['t ar'],cl)
        c=await pg.evaluate(CON,'#dlgX .ohwk .tg');t('kontrast znaczków (także „przyjazd”) ≥ 4,5',c and all(x[1]>=4.5 for x in c),c)
        await pg.click('#dlgOk');await pg.wait_for_timeout(250)
        t('„Zamknij” zamyka okno, planer zostaje',await pg.evaluate(DLG) is None and await pg.evaluate("()=>$('pick').style.display!=='none'"))
        # wyjazd w piątek wieczorem – dopisek przy piątku
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-15T19:50');renderAlts()}")
        r=await note(pg)
        t('wyjazd w piątek 19:50: napis „… już po zamknięciu”, nadal przycisk',r and 'już po zamknięciu' in r['t'] and r['role']=='button',r)
        await pg.focus('#ohinfo');await pg.keyboard.press('Enter');await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG);L=rows(d)
        fr=[x for x in L if x.startswith('Piątek')]
        t('Enter z klawiatury otwiera okno; „Piątek [przyjazd ok. 20:1x]: 08:00–20:00”',len(fr)==1 and re.match(r'^Piątek \[przyjazd ok\. 20:1\d\]: 08:00–20:00$',fr[0]) is not None,L)
        t('w poniedziałek – „dziś” bez dopisku przyjazdu','Poniedziałek [dziś]: 08:00–20:00' in L,L)
        cl=[x['c'] for x in (d or {}).get('L',[])]
        t('piątek (dzień przyjazdu) z paskiem, dziś wyróżniony',cl[:1]==['t'] and cl[4:5]==['ar'],cl)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(200)
        c=await pg.evaluate(CON,'#dlgX .ohwk .tg');t('w nocy: kontrast znaczków ≥ 4,5',c and all(x[1]>=4.5 for x in c),c)
        await pg.screenshot(path='/tmp/shots/v653_noc.png')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(200)
        await pg.keyboard.press('Escape');await pg.wait_for_timeout(250)
        t('Escape zamyka okno',await pg.evaluate(DLG) is None)
        # cel bez godzin – napis pusty, bez roli przycisku
        await pg.evaluate("()=>{planRoute.dt=null;F.to.pt.osm=undefined;F.to.pt.oh=undefined;renderAlts()}");await pg.wait_for_timeout(600)
        r=await note(pg,want=False)
        t('cel bez godzin: napis pusty, bez roli przycisku i bez Tab',r and r['t']=='' and r['role'] is None and r['ti'] is None,r)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
