# Wersja 369: planowanie w poziomie – po wyznaczeniu trasy dwie kolumny (adresy | wynik), wynik widoczny bez przewijania; bez trasy i w pionie – jedna kolumna
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v369.html');VER=os.environ.get('VER','wersja 369')
ST="""()=>{const L=$('rtL'),R=$('rtR'),cs=e=>e?getComputedStyle(e).display:null,ri=$('rinfo').getBoundingClientRect(),a=$('altlist').querySelector('.alt'),go=$('goRow').getBoundingClientRect();
  const ar=a?a.getBoundingClientRect():null,lr=L?L.getBoundingClientRect():null,rr=R?R.getBoundingClientRect():null;
  return {L:cs(L),R:cs(R),side:!!(lr&&rr&&lr.width>0&&rr.width>0&&rr.left>=lr.right-1),rinfoTop:Math.round(ri.top),altTop:ar?Math.round(ar.top):null,goTop:Math.round(go.top),H:innerHeight,cars:!!R&&R.contains($('pickcars'))}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((640,360),(844,390),(390,844)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==640:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(400)
            r=await pg.evaluate(ST)
            t(f'{W}×{H}: bez trasy – jedna kolumna jak dotąd',r['L']=='contents' and r['R']=='contents' and r['cars'],r)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route",timeout=40000);await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{showPlanner();$('pick').scrollTop=0;const b=$('pick').querySelector('.box');if(b)b.scrollTop=0}");await pg.wait_for_timeout(400)
            r=await pg.evaluate(ST)
            if W>H:
                t(f'{W}×{H}: po wyznaczeniu trasy – dwie kolumny obok siebie, wynik i pierwsza trasa widoczne nad „Jedź” bez przewijania',
                  r['L']=='block' and r['R']=='block' and r['side'] and r['rinfoTop']<r['H']*.5 and r['altTop'] is not None and r['altTop']<r['goTop']-40,r)
            else:
                t(f'{W}×{H}: w pionie – nadal jedna kolumna',r['L']=='contents' and r['R']=='contents',r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
