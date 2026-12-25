# Wersja 553: głos – „zapory nie działają”, „awaria przejazdu”, „światła na przejeździe nie działają” – pytanie „Zgłosić awarię najbliższego
# przejazdu?” (przejazd do 400 m) albo „… przejazdu w tym miejscu?”; „tak” – zgłoszenie awarii w miejscu przejazdu, „nie” – bez zgłoszenia;
# samo „światła nie działają” (np. na skrzyżowaniu) – bez pytania o przejazd
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v553.html');VER=os.environ.get('VER','wersja 553')
TO="()=>({vis:getComputedStyle($('evToast')).display!=='none',t1:$('evT1').textContent,b:[...$('evB').children].map(x=>x.textContent),mine:evMine.map(x=>[x.ty,x.lat,x.lon])})"
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)};evMine.length=0}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        await pg.evaluate("()=>{for(const k of [...xAll.keys()])xAll.delete(k)}")
        r=await say(pg,'awaria przejazdu');s=await pg.evaluate(TO)
        t('bez przejazdu w pobliżu – „Zgłosić awarię przejazdu w tym miejscu?”',r==['Zgłosić awarię przejazdu w tym miejscu?'] and s['vis'] and s['b']==['Zgłoś','Nie'] and s['mine']==[],(r,s))
        r=await say(pg,'nie');s=await pg.evaluate(TO)
        t('„nie” – bez zgłoszenia',not s['vis'] and s['mine']==[],(r,s))
        await pg.evaluate("()=>{xAll.set(990001,{id:990001,lat:51.1100,lon:17.0385,br:'yes'})}")
        r=await say(pg,'zapory nie działają');s=await pg.evaluate(TO)
        t('przejazd 230 m dalej – „Zgłosić awarię najbliższego przejazdu?”',r==['Zgłosić awarię najbliższego przejazdu?'] and s['t1']=='Zgłosić awarię najbliższego przejazdu?' and s['mine']==[],(r,s))
        r=await say(pg,'tak');s=await pg.evaluate(TO)
        t('„tak” – zgłoszona awaria w miejscu przejazdu',len(s['mine'])==1 and s['mine'][0][0]=='xfail' and abs(s['mine'][0][1]-51.11)<1e-4,(r,s))
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r=await say(pg,'światła nie działają');s=await pg.evaluate(TO)
        t('samo „światła nie działają” – bez pytania o przejazd',not any('przejazd' in x for x in r) and len(s['mine'])==1,(r,s))
        r=await say(pg,'światła na przejeździe nie działają')
        t('„światła na przejeździe nie działają” – pytanie o przejazd',r==['Zgłosić awarię najbliższego przejazdu?'],r)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
