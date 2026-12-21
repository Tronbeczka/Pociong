# Wersja 329: „czy jest szybsza trasa?” / „przelicz trasę” / „omiń korek” – szybsza o ≥ 2 min: nowa trasa i „Znaleziono szybszą trasę…”,
# inaczej „Obecna trasa jest najszybsza.”; błąd – „Nie udało się sprawdzić tras…”; bez trasy – „Nie ma wyznaczonej trasy.”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v329.html');VER=os.environ.get('VER','wersja 329')
async def ask(pg,txt,n=2,ms=15000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};window.__fr0=fetchRoute}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await ask(pg,'czy jest szybsza trasa')
        t('bez trasy: „Nie ma wyznaczonej trasy.”',sp==['Sprawdzam trasy…','Nie ma wyznaczonej trasy.'],sp)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("""async()=>{const x=await window.__fr0({lat:last.lat,lon:last.lon},endPt,null,true),a=(x.alts&&x.alts[0])||x,rem=routeRem(route);
          const same=Object.assign({},a,{duration:rem}),far=Object.assign({},a,{geometry:{type:'LineString',coordinates:a.geometry.coordinates.map(c=>[c[0]+0.01,c[1]+0.01])},duration:rem-300});
          window.__sa=sameAsRoute(route,same);window.__old=route;fetchRoute=async()=>Object.assign({},same,{alts:[same,far]})}""")
        sa=await pg.evaluate("()=>window.__sa")
        sp=await ask(pg,'czy jest szybsza trasa')
        ch=await pg.evaluate("()=>route!==window.__old&&!!route")
        t('szybsza o 5 min: „Znaleziono szybszą trasę. Zaoszczędzimy około 5 minut.” i nowa trasa',sp==['Sprawdzam trasy…','Znaleziono szybszą trasę. Zaoszczędzimy około 5 minut.'] and ch,(sa,sp,ch))   # sa – czy „ta sama” trasa z serwera pasuje do obecnej (informacyjnie)
        await pg.evaluate("()=>{const s2={geometry:{type:'LineString',coordinates:route.pts.map(p=>[p[1],p[0]])},duration:routeRem(route)};window.__old=route;fetchRoute=async()=>Object.assign({},s2,{alts:[s2]})}")
        sp=await ask(pg,'przelicz trasę')
        ch=await pg.evaluate("()=>route===window.__old")
        t('„przelicz trasę”, brak szybszej: „Obecna trasa jest najszybsza.”, trasa bez zmian',sp==['Sprawdzam trasy…','Obecna trasa jest najszybsza.'] and ch,(sp,ch))
        await pg.evaluate("()=>{fetchRoute=()=>Promise.reject(new Error('Failed to fetch'))}")
        sp=await ask(pg,'omiń korek')
        t('błąd: „Nie udało się sprawdzić tras. Spróbuj za chwilę.”',sp==['Sprawdzam trasy…','Nie udało się sprawdzić tras. Spróbuj za chwilę.'],sp)
        await pg.evaluate("()=>{fetchRoute=window.__fr0}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
