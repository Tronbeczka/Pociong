# Wersja 373: „Zgłoś zdarzenie” w poziomie od 800 px – kafelki w trzech kolumnach, cały panel (z 112 i „Anuluj”) bez przewijania, napisy się mieszczą;
# węziej i w pionie – dwie kolumny jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v373.html');VER=os.environ.get('VER','wersja 373')
ST="""()=>{const g=$('repGrid'),bs=[...g.children],c=$('repCancel').getBoundingClientRect(),s=$('repSheet');
  return {cols:getComputedStyle(g).gridTemplateColumns.split(' ').filter(Boolean).length,ov:bs.filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent),
    cancelIn:c.bottom<=innerHeight+1&&c.top>=0,scroll:s.scrollHeight>s.clientHeight+2}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H,cols in ((844,390,3),(932,430,3),(640,360,2),(390,844,2)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==844:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await pg.evaluate("()=>{$('repfab').click()}");await pg.wait_for_timeout(500)
            r=await pg.evaluate(ST)
            t(f'{W}×{H}: {cols} kolumny kafelków, napisy się mieszczą',r['cols']==cols and not r['ov'],r)
            if cols==3:t(f'{W}×{H}: cały panel bez przewijania („Anuluj” na ekranie)',r['cancelIn'] and not r['scroll'],r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
