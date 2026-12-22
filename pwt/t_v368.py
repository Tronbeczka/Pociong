# Wersja 368: podgląd manewru z listy „Przed nami” – podpis „Podgląd: …” z nazwą ulicy, odległością i informacją o powrocie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v368.html');VER=os.environ.get('VER','wersja 368')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate("""()=>{const rows=[...$('stepList').querySelectorAll('.slL>div.pv')],row=rows[2];const o={b:row.querySelector('b').textContent,s:(row.querySelector('small')||{}).textContent||'',d:row.querySelector('.slD').textContent};row.click();return o}""")
        await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>({vis:getComputedStyle($('evToast')).display!=='none',t1:$('evT1').textContent,t2:$('evT2').textContent,ic:$('evIc').innerHTML.length})")
        t('podpis „Podgląd: <manewr>” z ulicą, „za <odległość>” i „mapa sama wróci do jazdy”',q['vis'] and q['t1']=='Podgląd: '+r['b'] and (not r['s'] or r['s'] in q['t2']) and ('za '+r['d']) in q['t2'] and q['t2'].endswith('mapa sama wróci do jazdy'),(r,q))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
