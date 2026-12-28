# Wersja 638: komunikat „Cel może być zamknięty, gdy dojedziemy” – raz na cel (przez 30 min): po zmianie trasy (nowa trasa do tego samego celu)
# bez powtórki; po 30 min – znowu; inny cel – od razu
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v638.html');VER=os.environ.get('VER','wersja 638')
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
NEWR="""()=>{const o=route;route=Object.assign(Object.create(Object.getPrototypeOf(o)),o,{ohSaid:0,ohChk:0,sid:(o.sid||0)+1000});window.__said=[];$('evToast').style.display='none';ohArrive()}"""
SAID="()=>window.__said.filter(x=>/Cel może być zamknięty/.test(x)).length"
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}")
        await at(pg,'2027-01-11T19:40')
        await pg.evaluate("(a)=>{F.to.pt={lat:a[0],lon:a[1],label:'Sklep',oh:'Mo-Su 08:00-20:00'};F.to.el.value='Sklep';$('pick').style.display='flex';$('go').click()}",list(B))
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{route.ohChk=0;ohArrive()}");await pg.wait_for_timeout(400)
        n=await pg.evaluate(SAID)
        t('pierwszy komunikat o zamknięciu celu',ok and n==1,(ok,n))
        await pg.evaluate(NEWR);await pg.wait_for_timeout(400)
        n=await pg.evaluate(SAID);s=await pg.evaluate("()=>!!route.ohSaid")
        t('nowa trasa do tego samego celu (np. objazd) – bez powtórki',n==0 and not s,(n,s))
        await pg.evaluate("()=>{if(ohArrive.t)ohArrive.t-=31*60e3}")
        await pg.evaluate(NEWR);await pg.wait_for_timeout(400)
        n=await pg.evaluate(SAID)
        t('po 30 minutach – komunikat znowu',n==1,n)
        await pg.evaluate("()=>{endPt=Object.assign({},endPt,{lat:endPt.lat+.001})}")
        await pg.evaluate(NEWR);await pg.wait_for_timeout(400)
        n=await pg.evaluate(SAID)
        t('inny cel – komunikat od razu',n==1,n)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
