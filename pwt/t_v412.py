# Wersja 412: karta trasy – tekst „przez … · … km · przyjazd …” w jednym elemencie (równe odstępy), godzina przyjazdu wewnątrz
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v412.html');VER=os.environ.get('VER','wersja 412')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner();F.to.el.value='Cel';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.from.el.value='Start';F.from.pt={lat:51.1079,lon:17.0385,label:'Start'}}")
        ok=await pg.evaluate("()=>planRoute()")
        r=await pg.evaluate("""()=>[...document.querySelectorAll('#altlist .rcs')].map(e=>{const f=e.firstElementChild,t=e.firstChild;
          return {txtNode:t&&t.nodeType===3&&t.textContent.trim()!=='' ,inner:!!(f&&f.querySelector('.arr')),txt:f?f.textContent:''}})""")
        t('tekst karty w jednym elemencie, godzina przyjazdu w nim',ok and len(r)>=1 and all(not x['txtNode'] and x['inner'] and ' km · przyjazd ' in x['txt'] for x in r),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
