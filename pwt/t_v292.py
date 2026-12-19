# Wersja 292: zwroty do kierowcy bez rodzaju męskiego („Jedziemy już ponad dwie godziny”, „Jesteś u celu”, „Poza trasą – szukam…”)
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v292.html');VER=os.environ.get('VER','wersja 292')
async def main():
    t=T()
    code=open(APP).read()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        masc=sorted(set(re.findall(r"[A-Za-ząćęłńóśźżĄĆĘŁŃÓŚŹŻ]*łeś\b",code)))
        pan=re.findall(r"\bPan(?:a|u|em|ie)?\b",code)
        t('w tekstach aplikacji brak form „…łeś” i „Pan/Pana”',not masc and not pan,(masc,pan[:5]))
        r=await pg.evaluate("()=>[navStep({type:'arrive',mod:'right'},false).txt,navStep({type:'arrive',mod:''},false).txt,navStep({type:'arrive',mod:'left'},true).txt]")
        t('dojazd: „Jesteś u celu (po prawej)”, „Jesteś u celu”; z daleka „Cel podróży po lewej”',r==['Jesteś u celu (po prawej)','Jesteś u celu','Cel podróży po lewej'],r)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{drv.s=7300;drv.said=0;drv.last=Date.now();fatigue({lat:51.1079,lon:17.0385,speed:20})}")
        sp=await pg.evaluate("()=>window.__sp")
        t('przerwa: „Jedziemy już ponad dwie godziny. Proszę rozważyć krótki postój.”',any(x.startswith('Jedziemy już ponad dwie godziny. Proszę rozważyć krótki postój.') for x in sp),sp)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route",timeout=40000)
        r=await pg.evaluate("()=>{rerouting=true;navUpdate();const x=nav&&nav.then;rerouting=false;navUpdate();return x}")
        t('przeliczanie: „Poza trasą – szukam najszybszej drogi”',r=='Poza trasą – szukam najszybszej drogi',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
