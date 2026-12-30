# Wersja 649: lista „Przed nami” – przy celu z godzinami otwarcia: zamknięty w chwili przyjazdu – „przyjazd ok. HH:MM · zamknięte, gdy dojedziemy”;
# otwarty – bez dopisku; cel bez godzin – bez dopisku
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v649.html');VER=os.environ.get('VER','wersja 649')
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
ROW="()=>{const r=[...document.querySelectorAll('#stepList small')].map(x=>x.textContent).filter(x=>/^przyjazd ok\\./.test(x));return r.length?r[r.length-1]:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def start(pg,oh):
    await pg.evaluate("(a)=>{F.to.pt={lat:a[0],lon:a[1],label:'Sklep'};if(a[2])F.to.pt.oh=a[2];F.to.el.value='Sklep';$('pick').style.display='flex';$('go').click()}",[B[0],B[1],oh])
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none'&&nav)"):return True
        await pg.wait_for_timeout(250)
    return False
async def row(pg):
    await pg.evaluate("()=>{try{stepListClose()}catch(e){}stepListOpen()}");await pg.wait_for_timeout(400)
    return await pg.evaluate(ROW)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:20')
        ok=await start(pg,'Mo-Su 08:00-20:00')
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r=await row(pg)
        t('o 19:20 (przyjazd przed 20:00): „przyjazd ok. HH:MM” bez „zamknięte” (od 689 – „· otwarte do 20:00”, bo zamknięcie w ciągu godziny)',ok and r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d( · otwarte do 20:00)?$',r) is not None,(ok,r))
        await at(pg,'2027-01-11T19:40')
        r=await row(pg)
        t('o 19:40 (przyjazd po 20:00): „przyjazd ok. HH:MM · zamknięte, gdy dojedziemy”',r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d · zamknięte, gdy dojedziemy$',r) is not None,r)
        await pg.evaluate("()=>{stepListClose();clearRoute()}");await pg.wait_for_timeout(300)
        ok=await start(pg,None)
        r=await row(pg)
        t('cel bez godzin – bez dopisku',ok and r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d$',r) is not None,(ok,r))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
