# Wersja 407: wybór celu w planerze bez jazdy z trasą od razu wyznacza trasę (podgląd: opis i karty tras); „Jedź” rusza tą trasą, zamknięcie
# planera bez „Jedź” porzuca podgląd; w czasie jazdy z trasą wybór celu zmienia trasę dopiero po „Jedź”; przycisk „Dom”; przystanek i polecenie
# głosowe nie mylą stanu podglądu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v407.html');VER=os.environ.get('VER','wersja 407')
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':17.0},'recent':[]}
ST="()=>({r:!!route,end:endPt?[Math.round(endPt.lat*100),Math.round(endPt.lon*100)]:null,inf:$('rinfo').textContent,cards:document.querySelectorAll('#altlist .alt').length,pick:getComputedStyle($('pick')).display,pend:!!window.planPend})"
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        ok=await settle(pg,"()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!rerouting")
        r=await pg.evaluate(ST)
        t('wybór celu (start z GPS) – trasa od razu w planerze: opis i karta, planer otwarty',ok and r['end']==[5103,1677] and r['inf'].startswith('Trasa:') and r['cards']>=1 and r['pick']!='none' and r['pend'],r)
        await pg.click('#pickx');await pg.wait_for_timeout(400)
        r=await pg.evaluate(ST)
        t('zamknięcie planera bez „Jedź” – podgląd porzucony (bez trasy)',not r['r'] and not r['pend'],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!rerouting")
        await pg.click('#go')
        ok=await settle(pg,"()=>getComputedStyle($('pick')).display==='none'&&!!route&&!rerouting")
        r=await pg.evaluate(ST)
        t('„Jedź” – rusza tą trasą',ok and r['end']==[5103,1677] and not r['pend'],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel B',51.12,17.0])
        await pg.wait_for_timeout(1500);r=await pg.evaluate(ST)
        t('w czasie jazdy wybór innego celu nie zmienia trasy od razu',r['end']==[5103,1677] and not r['pend'],r)
        await pg.click('#pickx');await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('… zamknięcie planera – jazda trwa (trasa zostaje)',r['r'] and r['end']==[5103,1677],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.click('#go')
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.12,17.0)<300&&!rerouting")
        t('… „Jedź” – trasa do nowego celu',ok)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner();[...$('chips').children].find(b=>b.textContent==='Praca').click()}")
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.115,17.0)<300&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!rerouting")
        r=await pg.evaluate(ST)
        t('przycisk „Praca” – trasa od razu w planerze (podgląd)',ok and r['pend'],r)
        await pg.evaluate("()=>{showSug([{title:'Rynek',sub:'Wrocław',label:'Rynek, Wrocław',lat:51.11,lon:17.032}],'via');$('sug').firstChild.click()}")
        ok=await settle(pg,"()=>viaList.length===1&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        r=await pg.evaluate(ST)
        t('przystanek w podglądzie – trasa od nowa, dalej podgląd',ok and r['pend'],r)
        await pg.click('#pickx');await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('… zamknięcie planera – podgląd porzucony',not r['r'],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>window.voiceCmd('jedź do domu')")
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.12,17.0)<300&&!rerouting&&!!voiceGo.stop")
        r=await pg.evaluate(ST)
        t('polecenie głosowe po podglądzie – zwykła trasa (nie podgląd)',ok and not r['pend'],r)
        await pg.evaluate("()=>{voiceGo.stop()}");await pg.click('#pickx');await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('… zamknięcie planera – trasa zostaje',r['r'] and r['end']==[5112,1700],r)
        # podgląd i „jedziemy” głosem – to już jazda: zamknięcie planera nie porzuca trasy
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>window.voiceCmd('jedziemy')");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('podgląd i „jedziemy” – jazda (nie podgląd), planer schowany',r['r'] and not r['pend'] and r['pick']=='none',r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300);await pg.click('#pickx');await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('… otwarcie i zamknięcie planera – trasa zostaje',r['r'] and r['end']==[5103,1677],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
