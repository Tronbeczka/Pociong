# Wersja 636: planer – cel otwarty przy wyjeździe, ale zamknięty przed przyjazdem: „Cel: otwarte do 20:00, przyjazd ok. 20:08 – już po zamknięciu
# (godziny z OpenStreetMap)” (czerwony); bez zmian: otwarte przy przyjeździe, zamknięte już przy wyjeździe („Cel: zamknięte, gdy dojedziemy – …”), całą dobę
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v636.html');VER=os.environ.get('VER','wersja 636')
OUT='/tmp/shots/v636';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km – przejazd ok. 28 min (12 m/s)
Q=[]
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        Q.append(m.group(1)+m.group(2))
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    await route.fallback()
NOTE="()=>{const e=$('ohinfo');return e?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,ic:!!e.querySelector('svg'),d:getComputedStyle(e).display}:null}"
CON="""()=>{const k=$('ohinfo');let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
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
        await at(pg,'2027-01-11T19:40')
        ok=await pick(pg,{'title':'Apteka Testowa','sub':'Wrocław','label':'Apteka Testowa, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
        r=await note(pg)
        t('wyjazd 19:40, przyjazd ok. 20:08: „Cel: otwarte do 20:00, przyjazd ok. 20:08 – już po zamknięciu (godziny z OpenStreetMap)” – czerwony',
          ok and r and re.match(r'^Cel: otwarte do 20:00, przyjazd ok\. 20:0\d – już po zamknięciu \(godziny z OpenStreetMap\)$',r['t']) is not None and r['c']=='off',(ok,r))
        await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        arr=await pg.evaluate("()=>hmR(nowT()*1000+planRoute.r.duration*1000)")
        t('godzina przyjazdu w napisie = przewidywana',r and ('przyjazd ok. '+arr) in r['t'],(arr,r))
        await at(pg,'2027-01-11T19:20');await pg.evaluate("()=>{renderAlts()}")
        r=await note(pg)
        t('wyjazd 19:20 (przyjazd przed 20:00) – bez zmian: „Cel: otwarte do 20:00 (godziny z OpenStreetMap)”',r['t']=='Cel: otwarte do 20:00 (godziny z OpenStreetMap)' and r['c']=='on',r)
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-12T07:00');renderAlts()}")
        r=await note(pg)
        t('wyjazd 07:00 (zamknięte już przy wyjeździe) – bez zmian: „Cel: zamknięte, gdy dojedziemy – otwarcie o 08:00 …”',r['t']=='Cel: zamknięte, gdy dojedziemy – otwarcie o 08:00 (godziny z OpenStreetMap)',r)
        await pg.evaluate("()=>{planRoute.dt=new Date('2027-01-12T19:50');renderAlts()}")
        r=await note(pg)
        t('wyjazd jutro 19:50 – „Cel: otwarte do 20:00, przyjazd ok. 20:18 – już po zamknięciu …” (od 657 z „; wyjazd do ok. 19:2x, by zdążyć przed zamknięciem”)',re.match(r'^Cel: otwarte do 20:00, przyjazd ok\. 20:1\d – już po zamknięciu(; wyjazd do ok\. 19:2\d, by zdążyć przed zamknięciem)? \(godziny z OpenStreetMap\)$',r['t']) is not None,r)
        await pg.evaluate("()=>{planRoute.dt=null;F.to.pt.osm=undefined;F.to.pt.oh='24/7';renderAlts()}")
        r=await note(pg)
        t('całą dobę – „Cel: otwarte całą dobę (godziny z OpenStreetMap)”',r['t']=='Cel: otwarte całą dobę (godziny z OpenStreetMap)',r)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
