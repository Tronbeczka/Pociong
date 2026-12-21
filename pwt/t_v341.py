# Wersja 341: „gdzie jest toaleta?” – MOP na trasie (gdy jest), inaczej stacja paliw; z podpowiedzią o toaletach na stacjach i MOP-ach
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v341.html');VER=os.environ.get('VER','wersja 341')
PRE='Toalety są zwykle na stacjach paliw i w miejscach obsługi podróżnych. '
async def ask(pg,txt,ms=8000):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:[{id:6,kind:'fuel',lat:last.lat-900/111195,lon:last.lon,name:'Circle K'}]}}")
        sp=await ask(pg,'gdzie jest toaleta')
        t('bez trasy: stacja paliw w pobliżu z podpowiedzią',sp==[PRE+'Najbliższa stacja paliw: Circle K, 900 metrów stąd.'],sp)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{const al=route.along||0,q=routeAt(route,al+3000),f=routeAt(route,al+1000);poi=[{id:8,kind:'mop',lat:q[0],lon:q[1],name:'MOP Kąty'},{id:7,kind:'fuel',lat:f[0],lon:f[1],name:'Orlen'}]}")
        sp=await ask(pg,'toaleta')
        t('z trasą i MOP-em: „… Najbliższy MOP na trasie: MOP Kąty, za 3 kilometry.”',sp==[PRE+'Najbliższy MOP na trasie: MOP Kąty, za 3 kilometry.'],sp)
        await pg.evaluate("()=>{poi=poi.filter(x=>x.kind!=='mop')}")
        sp=await ask(pg,'gdzie jest wc')
        t('z trasą bez MOP-u: stacja paliw na trasie',sp==[PRE+'Najbliższa stacja paliw na trasie: Orlen, za kilometr.'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
