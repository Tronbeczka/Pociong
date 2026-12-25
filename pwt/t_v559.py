# Wersja 559: planer – rzędy przewijane w bok (wygląd auta, skróty celów) wygaszają się przy brzegu, za którym jest więcej:
# na początku – tylko z prawej, w środku – z obu stron, na końcu – tylko z lewej; rząd, który się mieści – bez wygaszenia
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v559.html');VER=os.environ.get('VER','wersja 559')
ST="(id)=>{const e=$(id);return {L:e.classList.contains('hsL'),R:e.classList.contains('hsR'),m:getComputedStyle(e).webkitMaskImage||getComputedStyle(e).maskImage,sw:e.scrollWidth,cw:e.clientWidth}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=320,h=760,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(500)
        a=await pg.evaluate(ST,'pickcars')
        t('320 px, wygląd auta: więcej kafelków z prawej – wygaszenie tylko z prawej',a['R'] and not a['L'] and 'linear-gradient' in (a['m'] or '') and a['sw']>a['cw'],a)
        await pg.evaluate("()=>{const e=$('pickcars');e.scrollLeft=60}");await pg.wait_for_timeout(250)
        a2=await pg.evaluate(ST,'pickcars')
        t('… przewinięty do środka – z obu stron',a2['R'] and a2['L'],a2)
        await pg.evaluate("()=>{const e=$('pickcars');e.scrollLeft=e.scrollWidth}");await pg.wait_for_timeout(250)
        a3=await pg.evaluate(ST,'pickcars')
        t('… na końcu – tylko z lewej',a3['L'] and not a3['R'],a3)
        c=await pg.evaluate(ST,'chips')
        t('skróty celów (Dom, Praca) mieszczą się – bez wygaszenia',not c['L'] and not c['R'] and c['sw']<=c['cw']+1 and (c['m'] in (None,'none','')),c)
        await pg.evaluate("()=>{places.recent=[{label:'Kąty Wrocławskie, Wrocław',lat:51.03,lon:16.77},{label:'Rynek, Oława',lat:50.94,lon:17.29},{label:'Sky Tower, Wrocław',lat:51.094,lon:17.019}];renderChips()}");await pg.wait_for_timeout(300)
        c2=await pg.evaluate(ST,'chips')
        t('… po dodaniu ostatnich celów rząd się nie mieści – wygaszenie z prawej (od razu, bez przewijania)',c2['R'] and not c2['L'] and c2['sw']>c2['cw'],c2)
        await pg.screenshot(path='/tmp/shots/t559.png')
        await pg.set_viewport_size({'width':844,'height':760});await pg.wait_for_timeout(500)
        a4=await pg.evaluate("()=>{const e=$('pickcars'),m=e.scrollWidth-e.clientWidth;return {L:e.classList.contains('hsL'),R:e.classList.contains('hsR'),m,sl:e.scrollLeft}}")
        t('po zmianie rozmiaru (844 px) wygaszenie zgodne z tym, czy rząd się mieści i gdzie jest przewinięty',a4['R']==(a4['m']>4 and a4['sl']<a4['m']-4) and a4['L']==(a4['m']>4 and a4['sl']>4),a4)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
