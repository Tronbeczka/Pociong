# Wersja 680: godziny otwarcia z OSM – n-ty dzień tygodnia w miesiącu („Su[-1]” – ostatnia niedziela, „Sa[1,3]”, „Su[1-2]”, także z miesiącami, np. niedziele
# handlowe) i dwukropek po dniach tygodnia („Mo-Fr: 08:00-16:00”); zapisy nadal nieobsługiwane („Su[-1] -1 day”, „Mo-Fr[1]”, „Su[6]”, „18:00+”) – bez godzin;
# tydzień w oknie „Godziny otwarcia” i pigułka w podglądzie miejsca
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v680.html');VER=os.environ.get('VER','wersja 680')
CASES=[
 ["Mo-Fr: 08:00-16:00", "2026-12-28T10:00", "otwarte do 16:00"],
 ["Mo-Fr: 08:00-16:00; Sa: 09:00-13:00", "2027-01-02T10:00", "otwarte do 13:00"],
 ["Mo-Sa 06:00-22:00; Su[-1] 10:00-18:00", "2027-01-31T12:00", "otwarte do 18:00"],
 ["Mo-Sa 06:00-22:00; Su[-1] 10:00-18:00", "2027-01-24T12:00", "zamknięte – otwarcie jutro o 06:00"],
 ["Mo-Sa 06:00-22:00; Su[-1] 10:00-18:00", "2027-01-30T23:00", "zamknięte – otwarcie jutro o 10:00"],
 ["Su[1] 09:00-13:00", "2027-01-03T10:00", "otwarte do 13:00"],
 ["Sa[1,3] 10:00-14:00", "2027-01-16T11:00", "otwarte do 14:00"],
 ["Sa[1-2] 10:00-14:00", "2027-01-09T11:00", "otwarte do 14:00"],
 ["Sa[1-2] 10:00-14:00", "2027-01-16T11:00", "zamknięte"],
 ["Su[1],Su[3] 10:00-12:00", "2027-01-17T11:00", "otwarte do 12:00"],
 ["Su,Su[-1] 10:00-12:00", "2027-01-10T11:00", "otwarte do 12:00"],
 ["Jan,Apr,Jun,Aug Su[-1] 10:00-16:00; Mo-Sa 06:00-22:00", "2027-01-31T11:00", "otwarte do 16:00"],
 ["Jan,Apr,Jun,Aug Su[-1] 10:00-16:00; Mo-Sa 06:00-22:00", "2027-02-28T11:00", "zamknięte – otwarcie jutro o 06:00"],
 ["Mo,Tu,We,Th,Fr,Sa,Su[1] 00:00-24:00", "2027-01-10T12:00", "zamknięte – otwarcie o północy"],
 ["Mo-Fr 18:00+", "2026-12-28T10:00", ""],
 ["Su[-1] -1 day 10:00-14:00", "2027-01-30T11:00", ""],
 ["Mo-Fr[1] 08:00-16:00", "2027-01-04T10:00", ""],
 ["Su[6] 10:00-12:00", "2027-01-03T11:00", ""],
 ["Su[0] 10:00-12:00", "2027-01-03T11:00", ""],
 ["Su[-1-2] 10:00-12:00", "2027-01-03T11:00", ""],
 ["PH[1] off", "2027-01-03T11:00", ""],
 ["Mo-Fr 08:00-16:00; Su[-1] off", "2027-01-29T10:00", "otwarte do 16:00"],
]
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(C)=>C.map(([s,t,e])=>{const ms=new Date(t).getTime();const x=ohTxt(ohState(ohParse(s),ms),ms).replace(/\\u00a0/g,' ');return x===e?null:[s,t,x,e]}).filter(Boolean)",CASES)
        t(f'parser: {len(CASES)} przypadków („Su[-1]”, „Sa[1,3]”, „Su[1-2]”, z miesiącami, „Mo-Fr:”, zapisy nadal nieobsługiwane)',r==[],r)
        if r:
            await b.close();t.end();return
        S='Mo-Sa 06:00-22:00; Su[-1] 10:00-18:00'
        w=await pg.evaluate("([s,a,b])=>[ohWeek(s,new Date(a).getTime()),ohWeek(s,new Date(b).getTime())].map(W=>W.L.map(x=>x.n+': '+x.h.join(', ')))",[S,'2027-01-25T10:00','2027-01-18T10:00'])
        t('okno tygodnia: ostatnia niedziela stycznia (31) – „10:00–18:00”, niedziela 24 – „zamknięte”, w tygodniu „06:00–22:00”',
          w[0][6]=='Niedziela: 10:00–18:00' and w[1][6]=='Niedziela: zamknięte' and w[0][0]=='Poniedziałek: 06:00–22:00',w)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await at(pg,'2027-01-31T12:00')
        await pg.evaluate("(s)=>{placePick({title:'Market Testowy',sub:'',label:'Market Testowy',lat:51.1079+30/111195,lon:17.0385+0.01,oh:s})}",S)
        q=None
        for _ in range(30):
            q=await pg.evaluate("()=>{const e=$('brwOh');return e&&getComputedStyle(e).display!=='none'?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className}:null}")
            if q:break
            await pg.wait_for_timeout(200)
        t('podgląd miejsca w ostatnią niedzielę o 12:00: pigułka „Otwarte do 18:00” (dotąd bez godzin)',q is not None and q['t']=='Otwarte do 18:00' and q['c'].split()[0]=='on',q)
        await pg.evaluate("()=>{$('brwOh').click()}");await pg.wait_for_timeout(500)
        d=await pg.evaluate("()=>$('dlg').classList.contains('open')?[...document.querySelectorAll('#dlg .ohwk li')].map(x=>x.textContent.replace(/\\u00a0/g,' ')):null")
        t('dotknięcie pigułki – okno tygodnia: dziś (niedziela) 10:00–18:00, kolejna niedziela – nie w tym tygodniu',d is not None and len(d)==7 and 'Niedziela' in d[0] and '10:00–18:00' in d[0] and '06:00–22:00' in d[1],d)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
