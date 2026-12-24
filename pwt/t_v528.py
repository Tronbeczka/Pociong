# Wersja 528: głos – „wznów trasę” (bez zapisanej trasy: podpowiedź; z zapisaną: trasa i jazda; w jeździe: „już wyznaczona”), samo
# „ostatni cel” (bez celów: podpowiedź; z ostatnim celem: trasa), „historia” / „pokaż historię” (lista przejazdów)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v528.html');VER=os.environ.get('VER','wersja 528')
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await say(pg,'historia')
        v=await pg.evaluate("()=>getComputedStyle($('histbox')).display!=='none'&&$('histbox').textContent.includes('Brak zapisanych')")
        t('„historia” – lista przejazdów (pusta), odpowiedź',v and r==['Historia przejazdów jest pusta – pojawi się po dojechaniu do celu.'],(v,r))
        await pg.evaluate("()=>{$('histbox').style.display='none';localStorage.setItem('hist',JSON.stringify([{t:Date.now()-3600e3,to:'Kąty Wrocławskie',km:21.5,min:24,est:22,x:2}]))}")
        r=await say(pg,'pokaż historię')
        v=await pg.evaluate("()=>getComputedStyle($('histbox')).display!=='none'&&$('histbox').textContent.includes('Kąty Wrocławskie')")
        t('„pokaż historię” – lista z przejazdem',v and r==['Historia przejazdów'],(v,r))
        await pg.evaluate("()=>{$('histbox').style.display='none'}")
        r=await say(pg,'ostatni cel')
        t('„ostatni cel” bez ostatnich celów – podpowiedź',r==['Nie ma jeszcze ostatnich celów.'],r)
        r=await say(pg,'wznów trasę')
        t('„wznów trasę” bez przerwanej trasy – podpowiedź',r==['Nie ma przerwanej trasy do wznowienia. Powiedz na przykład „jedź do ostatniego celu”.'],r)
        await pg.evaluate("()=>{localStorage.setItem('resume',JSON.stringify({t:Date.now()-600e3,to:{label:'Kąty Wrocławskie, Wrocław',lat:51.03,lon:16.77}}))}")
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>{window.voiceCmd('wznów trasę')}")
        ok=await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview&&!!endPt&&Math.abs(endPt.lat-51.03)<.01",20000)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„wznów trasę” z zapisaną trasą – trasa do celu i jazda',ok and sp[:1]==['Wznawiam trasę do: Kąty Wrocławskie'],(ok,sp))
        r=await say(pg,'wznów')
        t('„wznów” w jeździe – „Trasa jest już wyznaczona.”',r==['Trasa jest już wyznaczona.'],r)
        r=await say(pg,'zakończ nawigację',900)
        await pg.evaluate("()=>{places.recent=[{label:'Siechnice, Wrocław',lat:51.035,lon:17.15}]}")
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>{window.voiceCmd('ostatni cel')}")
        ok=await until(pg,"()=>window.__sp.some(x=>/^Trasa do: Siechnice gotowa$/.test(x))",20000)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„ostatni cel” – trasa do ostatniego celu',ok and sp[:1]==['Prowadzę do: Siechnice'],sp)
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
