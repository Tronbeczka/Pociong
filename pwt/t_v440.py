# Wersja 440: czytnik ekranu – okienka z komunikatami w niewidocznym obszarze „status” (#srLive), opis trasy w planerze (#rinfo) jako „status”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v440.html');VER=os.environ.get('VER','wersja 440')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        a=await pg.evaluate("()=>{const e=$('srLive');if(!e)return null;const r=e.getBoundingClientRect();return [e.getAttribute('role'),e.getAttribute('aria-live'),r.width<=1&&r.height<=1,e.textContent]}")
        t('niewidoczny obszar „status” dla czytnika ekranu',a is not None and a[:3]==['status','polite',True],a)
        await pg.evaluate("()=>note('Zapisano jako Dom','Kasztanowa 5, Wrocław')");await pg.wait_for_timeout(250)
        s1=await pg.evaluate("()=>$('srLive').textContent")
        t('okienko „Zapisano jako Dom” – tekst w obszarze „status”',s1=='Zapisano jako Dom. Kasztanowa 5, Wrocław',s1)
        await pg.evaluate("()=>{window.__mut=0;new MutationObserver(()=>window.__mut++).observe($('srLive'),{childList:true,characterData:true,subtree:true});note('Zapisano jako Dom','Kasztanowa 5, Wrocław')}");await pg.wait_for_timeout(250)
        m=await pg.evaluate("()=>[window.__mut,$('srLive').textContent]")
        t('ten sam komunikat drugi raz – obszar wyczyszczony i wypełniony od nowa (czytnik ogłasza znowu)',m[0]>=2 and m[1]=='Zapisano jako Dom. Kasztanowa 5, Wrocław',m)
        await pg.evaluate("()=>evToast('🧭 Jechać do: Rynek?','Wrocław',[['Jedź',()=>{}],['Nie',()=>{}]],5000)");await pg.wait_for_timeout(250)
        s2=await pg.evaluate("()=>$('srLive').textContent")
        t('pytanie z przyciskami – treść pytania (bez nazw przycisków)','Rynek' in s2 and 'Jedź' not in s2.replace('Jechać',''),s2)
        r=await pg.evaluate("()=>[$('rinfo').getAttribute('role'),$('rinfo').getAttribute('aria-live')]")
        t('opis trasy w planerze – „status”',r==['status','polite'],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>$('rinfo').textContent.indexOf('Trasa:')>=0"):ok=True;break
            await pg.wait_for_timeout(250)
        t('… z treścią trasy',ok)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
