# Wersja 345: lista „Przed nami” – tytuł w jednym wierszu, na telefonie w pionie przycisk „Powtórz” (pełna nazwa dla czytnika), na szerszym ekranie „Powtórz wskazówkę”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v345.html');VER=os.environ.get('VER','wersja 345')
HD="""()=>{const b=$('stepList').querySelector('.slH b'),r=$('stepList').querySelector('.slH button'),lh=parseFloat(getComputedStyle(b).lineHeight)||20,x=r.querySelector('.slRpX');
  const vis=!x||getComputedStyle(x).display!=='none',t='Powtórz'+(vis?' wskazówkę':'');
  const R=document.createRange();R.selectNodeContents(r);const rects=[...R.getClientRects()].filter(q=>q.width>2);const ys=new Set(rects.map(q=>Math.round((q.top+q.height/2)/6)));
  return {h:b.getBoundingClientRect().height,lh,t,al:r.getAttribute('aria-label'),lines:ys.size}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((320,568),(390,844),(640,360)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==320:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(400)
            r=await pg.evaluate(HD)
            t(f'{W} px: „Przed nami” w jednym wierszu',r['h']<r['lh']*1.6,r)
            if W<420:t(f'{W} px: przycisk „Powtórz” w jednym wierszu, dla czytnika „Powtórz wskazówkę”',r['t']=='Powtórz' and r['al']=='Powtórz wskazówkę' and r['lines']==1,r)
            else:t(f'{W} px: „Powtórz wskazówkę” w jednym wierszu',r['t']=='Powtórz wskazówkę' and r['lines']==1,r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W} px: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
