# Wersja 504: „Więcej opcji” – ✕ przy „Godzina wyjazdu” i „Przyjazd na godzinę”: widoczne tylko z godziną, czyści pole i liczy trasę od nowa,
# fokus na „Więcej opcji”; nazwy dla czytnika, rozmiar ≥ 40 px; wygląd w dzień i w nocy (zrzuty)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v504.html');VER=os.environ.get('VER','wersja 504')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
SET="([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
VIS="()=>({d:getComputedStyle($('depX')).display!=='none',a:getComputedStyle($('arrX')).display!=='none',dep:$('dep').value,arr:$('arrBy').value})"
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hint104':'1'})
            N='noc: ' if night else ''
            if not night:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner();$('more').open=true}");await pg.wait_for_timeout(300)
            await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
            ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.startsWith('Trasa:')",20000)
            r=await pg.evaluate(VIS)
            t(N+'bez godzin – bez ✕',ok and not r['d'] and not r['a'],r)
            d=(datetime.datetime.now()+datetime.timedelta(minutes=45)).replace(second=0,microsecond=0)
            await pg.evaluate(SET,['dep',dstr(d)])
            ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
            r=await pg.evaluate(VIS)
            t(N+'godzina wyjazdu – ✕ przy niej, przy przyjeździe nie',ok and r['d'] and not r['a'],r)
            if not night:
                q=await pg.evaluate("()=>{const b=$('depX'),r=b.getBoundingClientRect();return {w:Math.round(r.width),h:Math.round(r.height),l:b.getAttribute('aria-label'),svg:!!b.querySelector('svg')}}")
                t('✕ – „Usuń godzinę wyjazdu”, ikona, co najmniej 40×40 px',q['l']=='Usuń godzinę wyjazdu' and q['svg'] and q['w']>=40 and q['h']>=40,q)
            a=(datetime.datetime.now()+datetime.timedelta(minutes=80)).replace(second=0,microsecond=0)
            await pg.evaluate(SET,['arrBy',dstr(a)])
            ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
            r=await pg.evaluate(VIS)
            t(N+'przyjazd na godzinę (czyści wyjazd) – ✕ tylko przy przyjeździe',ok and r['a'] and not r['d'] and r['dep']=='',r)
            await pg.evaluate("()=>$('more').querySelector('.fld:has(#arrBy)')&&$('more').querySelector('.fld:has(#arrBy)').scrollIntoView({block:'center'})");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"/tmp/pwt/out/v504_{'n' if night else 'd'}.png")
            await pg.evaluate("()=>$('arrX').click()")
            ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
            r=await pg.evaluate(VIS);f=await pg.evaluate("()=>document.activeElement===$('more').querySelector('summary')")
            t(N+'✕ przy przyjeździe – bez godziny, trasa od teraz, ✕ znika, fokus na „Więcej opcji”',ok and r['arr']=='' and not r['a'] and f,(ok,r,f))
            await pg.evaluate(SET,['dep',dstr(d)])
            await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
            await pg.evaluate("()=>$('depX').click()")
            ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
            r=await pg.evaluate(VIS)
            t(N+'✕ przy wyjeździe – wyjazd teraz, trasa od teraz, ✕ znika',ok and r['dep']=='' and not r['d'],(ok,r))
            if not night:
                await pg.evaluate("(v)=>{$('dep').value=v;moreSum()}",dstr(d))
                r=await pg.evaluate(VIS)
                t('godzina wpisana bez zdarzeń (np. „Porównaj godziny wyjazdu”) + opis – ✕ widać',r['d'],r)
            err=[l for l in logs if 'pageerror' in l]
            t(N+'bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
