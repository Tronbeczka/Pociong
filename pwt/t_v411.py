# Wersja 411: karta trasy – nazwa drogi jako tekst (bez wstrzykiwania znaczników); godzina przyjazdu odświeżana co 30 s przy otwartym planerze
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v411.html');VER=os.environ.get('VER','wersja 411')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("""()=>{const g={type:'LineString',coordinates:[[17.0385,51.1079],[17.04,51.11]]};
          planRoute.alts=[{distance:6000,duration:600,steps:[{ref:'',name:'Most <b>Grunwaldzki</b> & Co',dist:5000}],xsN:[],geometry:g},{distance:6500,duration:700,steps:[],xsN:[],geometry:g}];planRoute.r=planRoute.alts[0];
          showPlanner();renderAlts();const e=document.querySelector('#altlist .rcs');return {txt:e.textContent.split(' · ')[0],tags:e.querySelectorAll('b').length}}""")
        t('nazwa drogi ze znakami „<”, „&” – jako tekst, bez znaczników w karcie',r=={'txt':'przez: Most <b>Grunwaldzki</b> & Co','tags':0},r)
        await pg.evaluate("()=>{$('pickx').click();showPlanner();F.to.el.value='Cel';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.from.el.value='Start';F.from.pt={lat:51.1079,lon:17.0385,label:'Start'}}")
        ok=await pg.evaluate("()=>planRoute()")
        a0=await pg.evaluate("()=>document.querySelector('#altlist .arr').textContent")
        await pg.evaluate("()=>{const r=Date.now.bind(Date),d=Date.now()-r();window.__dn=r;Date.now=()=>r()+600000}")
        await pg.wait_for_timeout(31500)
        r=await pg.evaluate("()=>{const a=document.querySelector('#altlist .arr').textContent,f=x=>'przyjazd '+new Date(x+planRoute.r.duration*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),exp=[f(Date.now()+60000),f(Date.now()),f(Date.now()-60000)];Date.now=window.__dn;return {a,exp}}")
        t('po 10 minutach w planerze godzina przyjazdu przesunięta (odświeżanie co 30 s; ±1 min – granica minuty)',ok and r['a']!=a0 and r['a'] in r['exp'],(a0,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
