# Wersja 406: karty tras – numer drogi po „przez” („przez DK94”), nazwa ulicy po dwukropku („przez: Legnicka”)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v406.html');VER=os.environ.get('VER','wersja 406')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("""()=>{const mk=st=>({distance:6000,duration:600,steps:st,xsN:[],geometry:{type:'LineString',coordinates:[[17.0385,51.1079],[17.04,51.11]]}});
          planRoute.alts=[mk([{ref:'94',name:'',dist:5000}]),mk([{ref:'',name:'Legnicka',dist:5000}]),mk([{ref:'A4;E40',name:'',dist:5000}])];planRoute.r=planRoute.alts[0];
          showPlanner();renderAlts();return [...document.querySelectorAll('#altlist .rcs')].map(e=>e.textContent.split(' · ')[0])}""")
        t('„przez DK94”, „przez: Legnicka”, „przez A4”',r==['przez DK94','przez: Legnicka','przez A4'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
