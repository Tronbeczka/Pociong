# Wersja 414: po usunięciu trasy planer bez starych kart, opisu i „Pobierz mapę trasy”; zamiana startu i celu przy podglądzie z GPS – podgląd porzucony
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v414.html');VER=os.environ.get('VER','wersja 414')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
ST="()=>({cards:document.querySelectorAll('#altlist .alt').length,inf:$('rinfo').textContent,dl:$('dlmap').style.display,r:!!route})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        r0=await pg.evaluate(ST)
        await pg.click('#pickx');await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ST)
        t('podgląd porzucony – po ponownym otwarciu planera bez starych kart, opisu i „Pobierz mapę”',r0['cards']>=1 and r0['dl']=='block' and r=={'cards':0,'inf':'','dl':'none','r':False},(r0,r))
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.click('#go');await settle(pg,"()=>getComputedStyle($('pick')).display==='none'&&!rerouting")
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate(ST)
        t('„Zakończ” – planer bez starej trasy',r=={'cards':0,'inf':'','dl':'none','r':False} and await pg.evaluate("()=>getComputedStyle($('pick')).display")!='none',r)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.click('#swapAB');await pg.wait_for_timeout(300)
        r=await pg.evaluate(ST);f=await pg.evaluate("()=>[F.from.el.value,F.to.el.value]")
        t('zamiana startu i celu przy podglądzie z GPS – podgląd porzucony, „Wybierz cel”',r=={'cards':0,'inf':'Wybierz cel','dl':'none','r':False} and f==['Cel A, Wrocław',''],(r,f))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
