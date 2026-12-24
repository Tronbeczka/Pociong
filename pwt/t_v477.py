# Wersja 477: „Więcej opcji” – nazwy dla czytnika ekranu: godzina wyjazdu, rodzaj napędu, bak/bateria, spalanie/zużycie, stan baku/baterii
# (zmieniają się z rodzajem napędu); axe bez naruszeń w otwartych „Więcej opcji”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v477.html');VER=os.environ.get('VER','wersja 477')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run($('more'),{resultTypes:['violations']});return r.violations.map(v=>v.id+':'+v.nodes.map(n=>n.target.join(' ')).join(','))}"""
NM="()=>['dep','fuelType','fuelCap','fuelCons','fuelLvl','arrBy'].map(id=>$(id).getAttribute('aria-label'))"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner();$('more').open=true}");await pg.wait_for_timeout(400)
        n=await pg.evaluate(NM)
        t('nazwy pól (silnik spalinowy)',n==['Godzina wyjazdu (puste – teraz)','Rodzaj napędu','Pojemność baku w litrach','Spalanie w litrach na 100 km','Stan baku w procentach','Przyjazd na godzinę'],n)
        await pg.select_option('#fuelType','1');await pg.wait_for_timeout(300)
        n=await pg.evaluate(NM)
        t('auto elektryczne – nazwy zmienione razem z podpowiedziami',n[2:5]==['Pojemność baterii w kWh','Zużycie energii w kWh na 100 km','Stan baterii w procentach'],n)
        await pg.select_option('#fuelType','0');await pg.wait_for_timeout(200)
        await pg.add_script_tag(content=AXE)
        v=await pg.evaluate(RUN)
        t('axe w „Więcej opcji” – bez naruszeń',v==[],v)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
