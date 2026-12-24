# Wersja 530: głos – „statystyki”, „ile dziś przejechaliśmy”, „ile kilometrów w tym tygodniu” (kilometry dziś / w tygodniu / razem,
# odmiana „kilometry/kilometrów”), bez jazdy dziś, bez żadnych kilometrów; „osiągnięcia” – ekran osiągnięć
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v530.html');VER=os.environ.get('VER','wersja 530')
def km(n):
    n=int(n+0.5)   # jak Math.round w JS (round w Pythonie zaokrągla 10,5 do 10)
    if n==1:return '1 kilometr'
    f='kilometry' if 2<=n%10<=4 and not 12<=n%100<=14 else 'kilometrów'
    return f'{n} {f}'
async def say(pg,txt,ms=600):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{ACH_ST.km=0;ACH_ST.d={}}")
        r=await say(pg,'statystyki')
        t('„statystyki” bez kilometrów – podpowiedź',r==['Nie ma jeszcze przejechanych kilometrów – liczą się w czasie jazdy.'],r)
        await pg.evaluate("()=>{ACH_ST.km=1234.4;ACH_ST.d={};ACH_ST.d[dayKey()]=23.4;ACH_ST.d[dayKey(-1)]=10.2;ACH_ST.d[dayKey(-9)]=50}")
        w=await pg.evaluate("()=>weekKm(0)")
        for ph in ['ile dziś przejechaliśmy','ile kilometrów w tym tygodniu','przebieg']:
            r=await say(pg,ph)
            t(f'„{ph}” – dziś, w tym tygodniu, razem',r==[f'Dzisiaj 23 kilometry. W tym tygodniu {km(w)}, razem 1234 kilometry.'],(r,w))
        await pg.evaluate("()=>{ACH_ST.d[dayKey()]=0.3;ACH_ST.km=21}")
        w=await pg.evaluate("()=>weekKm(0)")
        r=await say(pg,'ile przejechaliśmy')
        t('bez jazdy dziś – „Dzisiaj jeszcze bez jazdy.”',r==[f'Dzisiaj jeszcze bez jazdy. W tym tygodniu {km(w)}, razem 21 kilometrów.'],(r,w))
        r=await say(pg,'osiągnięcia')
        o=await pg.evaluate("()=>$('achv').classList.contains('open')")
        t('„osiągnięcia” – ekran osiągnięć',o and r==['Osiągnięcia'],(o,r))
        r=await say(pg,'wstecz')
        o=await pg.evaluate("()=>$('achv').classList.contains('open')")
        t('„wstecz” zamyka osiągnięcia',not o,(o,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
