# Wersja 401: karta trasy z główną drogą („przez DK94 · … km · przyjazd …”); numery krajowe/wojewódzkie jako DK/DW, bez numeru – nazwa
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v401.html');VER=os.environ.get('VER','wersja 401')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        u=await pg.evaluate("""()=>[
          viaRoad({distance:6000,steps:[{ref:'94',name:'Legnicka',dist:5000},{ref:'',name:'Rynek',dist:300}]}),
          viaRoad({distance:30000,steps:[{ref:'A4;E40',name:'Autostrada',dist:20000},{ref:'455',name:'',dist:4000}]}),
          viaRoad({distance:8000,steps:[{ref:'455',name:'',dist:4000},{ref:'',name:'Kasztanowa',dist:3000}]}),
          viaRoad({distance:4000,steps:[{ref:'',name:'Kasztanowa',dist:2500},{ref:'',name:'Lipowa',dist:1000}]}),
          viaRoad({distance:40000,steps:[{ref:'',name:'Krótka',dist:2000},{ref:'',name:'Mała',dist:1900}]}),
          viaRoad({distance:5000,steps:[]})]""")
        t('główna droga: DK94, A4, DW455, nazwa ulicy, za krótka – nic, bez kroków – nic',u==['DK94','A4','DW455','Kasztanowa','',''],u)
        await pg.evaluate("()=>{showPlanner();F.to.el.value='Cel';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.from.el.value='Start';F.from.pt={lat:51.1079,lon:17.0385,label:'Start'}}")
        ok=await pg.evaluate("()=>planRoute()")
        await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({cards:[...document.querySelectorAll('#altlist .rcs')].map(e=>e.textContent),via:(planRoute.alts||[planRoute.r]).map(x=>viaRoad(x))})")
        t('karty tras: „przez <droga> · … km · przyjazd …”',ok and len(r['cards'])>=1 and all(v and (c.startswith('przez '+v+' · ') or c.startswith('przez: '+v+' · ')) and ' km · przyjazd ' in c for c,v in zip(r['cards'],r['via'])),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
