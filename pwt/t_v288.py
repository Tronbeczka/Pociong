# Wersja 288: parking przy celu – liczba miejsc z odmianą („3 miejsca”, „1 miejsce”, „40 miejsc”)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v288.html');VER=os.environ.get('VER','wersja 288')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!endPt&&route.len>2500",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none';$('evToast').style.display='none'}")
        out=[]
        for cap in ['3','1','40','22','dużo']:
            r=await pg.evaluate("""(cap)=>{pkOffered=null;pkGoal=null;route.along=route.len-1000;$('evToast').style.display='none';
              parkCand=()=>({o:{name:'Parking Test',fee:'no',cap,lat:endPt.lat+.001,lon:endPt.lon},d:120});
              parkCheck({lat:endPt.lat,lon:endPt.lon,speed:8});return null}""",cap)
            for _ in range(20):
                q=await pg.evaluate("()=>$('evToast').style.display==='block'?$('evT2').textContent:null")
                if q:break
                await pg.wait_for_timeout(250)
            out.append(q)
        t('„3 miejsca”, „1 miejsce”, „40 miejsc”, „22 miejsca”; opis nie-liczbowy pominięty',out==['Parking Test · 120 m od celu · bezpłatny · 3 miejsca','Parking Test · 120 m od celu · bezpłatny · 1 miejsce',
          'Parking Test · 120 m od celu · bezpłatny · 40 miejsc','Parking Test · 120 m od celu · bezpłatny · 22 miejsca','Parking Test · 120 m od celu · bezpłatny'],out)
        code=open(APP).read()
        t('w kodzie: liczba miejsc zawsze z odmianą',code.count("+' miejsc'")==1 and "pk.x.cap+' miejsc'):''" in code,code.count("+' miejsc'"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
