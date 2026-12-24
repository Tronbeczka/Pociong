# Wersja 400: karta trasy w planerze z godziną przyjazdu (teraz + czas jazdy; przy wyjeździe o wybranej godzinie – od niej)
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v400.html');VER=os.environ.get('VER','wersja 400')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner();F.to.el.value='Cel';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.from.el.value='Start';F.from.pt={lat:51.1079,lon:17.0385,label:'Start'}}")
        ok=await pg.evaluate("()=>planRoute()")
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>{const e=document.querySelector('#altlist .rcs');const d=planRoute.r.duration;const a=new Date(Math.round((Date.now()+d*1000)/60000)*60000);return {txt:e?e.textContent:'',exp:[a,new Date(a.getTime()-60000)].map(x=>x.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}))}}")   # od wersji 503 zaokrąglona do minuty
        t('karta trasy: „… km · przyjazd GG:MM” (teraz + czas jazdy)',ok and any(r['txt'].endswith(' · przyjazd '+x) for x in r['exp']) and ' km' in r['txt'],r)
        dep=(datetime.datetime.now()+datetime.timedelta(hours=3)).replace(second=0,microsecond=0)
        await pg.evaluate("(v)=>{$('dep').value=v}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await pg.evaluate("()=>planRoute()")
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>{const e=document.querySelector('#altlist .rcs');const d=planRoute.r.duration,dt=planRoute.dt;return {txt:e?e.textContent:'',dt:!!dt,exp:dt?new Date(Math.round((dt.getTime()+d*1000)/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):''}}")   # 503: zaokrąglona
        t('wyjazd o wybranej godzinie – przyjazd liczony od niej',ok and r['dt'] and r['txt'].endswith(' · przyjazd '+r['exp']),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
