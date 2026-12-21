# Wersja 301: polecenia głosowe „stacja paliw po drodze”, „gdzie zatankować”, „ładowarka”, „MOP” – najbliższe miejsce na trasie (bez trasy: w pobliżu),
# podpowiedź z „Dodaj przystanek” / „Prowadź” i „Więcej”, odpowiedź głosem; „ile paliwa zostało” to nie szukanie stacji
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v301.html');VER=os.environ.get('VER','wersja 301')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent),ic:$('evToast').dataset.k}:null"
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # bez trasy – ładowarka w pobliżu (wyniki „W pobliżu” podane wprost)
        await pg.evaluate("()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:[{id:5,kind:'charge',lat:last.lat+300/111195,lon:last.lon,name:'GreenWay'},{id:6,kind:'fuel',lat:last.lat-900/111195,lon:last.lon,name:'Circle K'}]}}")
        sp,q=await say(pg,'gdzie jest ładowarka')
        t('bez trasy: „Najbliższa ładowarka: GreenWay, 300 metrów stąd.”',sp==['Najbliższa ładowarka: GreenWay, 300 metrów stąd.'],sp)
        t('… podpowiedź „Ładowarka w pobliżu” z „Prowadź” i „Więcej” (ikona zamiast emoji)',q and q['t1']=='Ładowarka w pobliżu' and q['t2']=='GreenWay · 300 m stąd' and q['b']==['Prowadź','Więcej'],q)
        sp,q=await say(pg,'najbliższy mop')
        t('bez trasy MOP: „Najbliższy MOP podpowiem po wyznaczeniu trasy.”',sp==['Najbliższy MOP podpowiem po wyznaczeniu trasy.'],sp)
        # trasa – stacja 2 km przed autem
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{const al=route.along||0,q=routeAt(route,al+2000);poi=[{id:7,kind:'fuel',lat:q[0],lon:q[1],name:'Orlen'}]}")
        sp,q=await say(pg,'stacja paliw po drodze')
        t('na trasie: „Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.”',sp==['Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.'],sp)
        t('… podpowiedź „Stacja paliw po drodze · Orlen · za 2,0 km” z „Dodaj przystanek” i „Więcej”',q and q['t1']=='Stacja paliw po drodze' and q['t2']=='Orlen · za 2,0 km' and q['b']==['Dodaj przystanek','Więcej'],q)
        sp,q=await say(pg,'gdzie zatankować')
        t('„gdzie zatankować” – to samo',sp==['Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.'],sp)
        await pg.evaluate("()=>[...$('evB').children][0].click()")
        for _ in range(40):
            if await pg.evaluate("()=>viaList.some(v=>v.label==='Orlen')&&!rerouting"):break
            await pg.wait_for_timeout(250)
        r=await pg.evaluate("()=>({v:viaList.map(v=>v.label),rr:rerouting})")
        t('„Dodaj przystanek”: Orlen na trasie jako przystanek',r['v']==['Orlen'] and not r['rr'],r)
        sp,q=await say(pg,'najbliższy mop')
        t('brak MOP-a na trasie: „Na trasie przed nami nie ma MOP-ów.”',sp==['Na trasie przed nami nie ma MOP-ów.'],sp)
        sp,q=await say(pg,'ile paliwa zostało')
        t('„ile paliwa zostało” – nie szuka stacji',not any('stacja paliw' in x for x in sp) and q is None or (q and 'Stacja' not in q['t1']),(sp,q))
        await pg.evaluate("()=>{const L=$('dlg');if(L.classList.contains('open'))$('dlgOk').click()}")
        sp,q=await say(pg,'pomoc')
        t('przykłady poleceń: „Stacja paliw po drodze”',await pg.evaluate("()=>[...$('dlgP').querySelectorAll('.nw')].some(x=>x.textContent.startsWith('„Stacja paliw po drodze”'))"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
