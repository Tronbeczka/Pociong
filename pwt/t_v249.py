# Wersja 249: pasek dolny bez trasy – podpowiedź i dotknięcie otwiera planowanie trasy; z trasą – jak dotąd (widok całej trasy).
# APP=/tmp/app/v249.html VER="wersja 249" python3 t_v249.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v249.html');VER=os.environ.get('VER','wersja 249')
async def main():
    async with async_playwright() as p:
        for (w,h) in ((390,844),(375,667),(844,390)):
            b,pg,logs=await launch(p,w=w,h=h,lat=51.1079,lon=17.0385,app=APP)
            if w==390:t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
            r=await pg.evaluate("()=>{const s=$('bsub'),r=s.getBoundingClientRect();return {t:s.textContent,w:Math.round(r.width),sw:s.scrollWidth,cw:s.clientWidth,h:Math.round(r.height),lh:parseFloat(getComputedStyle(s).lineHeight)||0}}")
            P(w,h,r)
            t(f'{w}×{h}: bez trasy podpowiedź w pasku mieści się (bez ucięcia)',r['t']=='Dotknij, aby wyznaczyć trasę' and r['h']<=20 and r['sw']<=r['cw']+1,r)
            if w==390:
                r=await pg.evaluate("()=>{$('pick').style.display='none';$('bmid').click();return $('pick').style.display}")
                t('dotknięcie paska bez trasy otwiera planowanie trasy',r=='flex',r)
                await pg.evaluate("()=>{$('pick').style.display='none'}")
                await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
                await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
                await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1200)
                r=await pg.evaluate("async()=>{window.__ro=0;const o=routeOverview;routeOverview=function(){__ro++;return o.apply(this,arguments)};$('bmid').click();await new Promise(r=>setTimeout(r,300));routeOverview=o;return {ro:__ro,pick:$('pick').style.display,sub:$('bsub').textContent}}")
                t('z trasą dotknięcie paska – widok całej trasy (jak dotąd), bez planowania',r['ro']==1 and r['pick']!='flex' and 'przyjazd' in r['sub'],r)
                t('bez błędów',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
            await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
