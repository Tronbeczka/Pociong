# Wersja 592: HUD bez sygnału GPS – prędkość przygaszona do 40% (duże cyfry), napis „km/h” tylko do 50% (kontrast ≥ 4,5:1); axe na HUD bez naruszeń.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v592.html');VER=os.environ.get('VER','wersja 592')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.__gpsLostTest=true}")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        d=40
        for i in range(4):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(600)
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(400)
        n=await pg.evaluate("()=>({s:+getComputedStyle($('hudSpd')).opacity,u:+getComputedStyle($('hudU')).opacity})")
        t('HUD z sygnałem: prędkość 100%, „km/h” 65% (jak dotąd)',n['s']>0.99 and abs(n['u']-0.65)<0.02,n)
        await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-40000;gpsRaw=null;infoRefresh()}");await pg.wait_for_timeout(900)
        r=await pg.evaluate("()=>({cls:$('hud').classList.contains('nogps'),s:+getComputedStyle($('hudSpd')).opacity,u:+getComputedStyle($('hudU')).opacity})")
        t('HUD bez sygnału GPS: prędkość 40%, „km/h” 50%',r['cls'] and abs(r['s']-0.4)<0.02 and abs(r['u']-0.5)<0.02,r)
        await pg.add_script_tag(content=AXE)
        v=await pg.evaluate("async()=>{const r=await axe.run($('hud'),{resultTypes:['violations']});return r.violations.map(v=>v.id+'('+v.nodes.length+'): '+v.nodes.map(n=>String(n.html).slice(0,60)).join(' ; '))}")
        t('axe na HUD bez sygnału GPS – bez naruszeń',not v,v)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
