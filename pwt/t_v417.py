# Wersja 417: „Dom” / „Praca” bez adresu – podpowiedź w okienku, opis trasy w planerze zostaje
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v417.html');VER=os.environ.get('VER','wersja 417')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps({'home':None,'work':None,'recent':[]})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Sky Tower',51.0945,17.019])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        for nm,k in (('Dom','domu'),('Praca','pracy')):
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
            await pg.evaluate("(n)=>{[...$('chips').children].find(b=>b.textContent===n).click()}",nm);await pg.wait_for_timeout(300)
            r=await pg.evaluate("()=>({toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent]:null,inf:$('rinfo').textContent.slice(0,6),end:endPt?Math.round(endPt.lat*1000):null})")
            t(f'„{nm}” bez adresu – okienko z podpowiedzią, trasa i jej opis bez zmian',r=={'toast':[f'Adres {k} nie jest zapisany',f'Wybierz cel i dotknij „Zapisz jako {nm}”.'],'inf':'Trasa:','end':51095},r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
