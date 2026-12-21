# Wersja 296: historia, statystyki i podsumowanie jazdy jako arkusz od dołu – nie zasłania banera ze wskazówką; w poziomie panel po prawej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v296.html');VER=os.environ.get('VER','wersja 296')
HIST='[{"t":1766000000000,"to":"Rynek, Wrocław","km":12.4,"min":23,"est":21},{"t":1765900000000,"to":"Praca","km":8.1,"min":17,"est":18}]'
GEO="()=>{const e=$('histbox'),q=e.getBoundingClientRect(),cs=getComputedStyle(e),tp=$('top').getBoundingClientRect(),c=[...e.querySelectorAll(':scope>button')].pop().getBoundingClientRect();return {vis:cs.display!=='none',top:q.top,bottom:q.bottom,left:q.left,right:q.right,W:innerWidth,H:innerHeight,ban:tp.bottom,rad:cs.borderTopLeftRadius,z:cs.zIndex,cb:c.bottom}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':HIST})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{openSettings();setCat('data');$('hist').click()}");await pg.wait_for_timeout(700)
        g=await pg.evaluate(GEO)
        t('historia w czasie trasy: arkusz przy dolnej krawędzi, pod banerem (nie zasłania wskazówki)',g['vis'] and abs(g['bottom']-g['H'])<=1 and g['top']>=g['ban'] and g['left']==0 and g['right']==g['W'],g)
        t('zaokrąglone górne rogi, nad paskiem dolnym (z-index 3250), „Zamknij” na ekranie',g['rad']=='28px' and g['z']=='3250' and g['cb']<=g['H'],g)
        await pg.evaluate("()=>{$('histbox').style.display='none';openSettings();setCat('data');$('xstat').click()}");await pg.wait_for_timeout(600)
        g=await pg.evaluate(GEO)
        t('statystyki przejazdów – ten sam arkusz',g['vis'] and abs(g['bottom']-g['H'])<=1 and g['top']>=g['ban'],g)
        await pg.evaluate("()=>{$('histbox').style.display='none'}")
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{openSettings();setCat('data');$('hist').click()}");await pg.wait_for_timeout(700)
        g=await pg.evaluate(GEO)
        t('w poziomie: panel po prawej (najwyżej 62% szerokości), do dolnej krawędzi',g['vis'] and g['right']==g['W'] and g['left']>=g['W']*0.37 and abs(g['bottom']-g['H'])<=1,g)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
