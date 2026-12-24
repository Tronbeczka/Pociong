# Wersja 489: komunikat o spóźnieniu – ikona zegara w kolorze ostrzeżenia, tytuł bez znaku ⏰ (jak inne komunikaty); dzień i noc
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v489.html');VER=os.environ.get('VER','wersja 489')
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hint104':'1'})
            if not night:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=500)
            k=await pg.evaluate("()=>evKind('⏰ Spóźnienie')")
            if not night:t('evKind(„⏰ Spóźnienie”) – zegar, ostrzeżenie, tytuł „Spóźnienie”',k=={'ik':'clock','kd':'warn','txt':'Spóźnienie'},k)
            await pg.evaluate("()=>evToast('⏰ Spóźnienie','Przyjazd ok. 08:06 – 6 min po czasie (cel 08:00)',null,8000)");await pg.wait_for_timeout(500)
            r=await pg.evaluate("""()=>{const e=$('evToast'),c=getComputedStyle(e);return {vis:c.display!=='none',t1:$('evT1').textContent,k:e.dataset.k,ic:$('evIc').innerHTML.includes(ICO.clock?ICO.clock.slice(0,20):'M12 21a9 9'),evc:e.style.getPropertyValue('--evc')}}""")
            t(('noc' if night else 'dzień')+': na ekranie „Spóźnienie” z ikoną zegara, kolor ostrzeżenia',r['vis'] and r['t1']=='Spóźnienie' and r['k']=='warn' and r['ic'] and r['evc'].strip()=='#f5a524',r)
            await pg.screenshot(path=f"/tmp/pwt/out/v489_{'n' if night else 'd'}.png")
            if not night:   # komunikat z arrChk: godziny ze spacją nierozdzielającą (bez łamania „cel 08:00”); trasa podstawiona na chwilę (synchronicznie)
                r=await pg.evaluate("""()=>{const L=[],e=evToast,r0=route,e0=endPt,rr=routeRem;evToast=function(a,b){L.push(b);return e.apply(this,arguments)};
                  try{route={len:1000,along:0};endPt={lat:51.1,lon:17.03};window.arrGoal={t:Date.now()-10*60000,lat:51.1,lon:17.03,w:0};routeRem=()=>0;arrChk()}
                  finally{route=r0;endPt=e0;routeRem=rr;evToast=e;window.arrGoal=null}return L}""")
                t('komunikat o spóźnieniu – „Przyjazd ok.\\u00a0HH:MM … (cel\\u00a0HH:MM)”',len(r)==1 and r[0].startswith('Przyjazd ok.\xa0') and '\xa0min po czasie (cel\xa0' in r[0],r)
            err=[l for l in logs if 'pageerror' in l]
            t(('noc' if night else 'dzień')+': bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
