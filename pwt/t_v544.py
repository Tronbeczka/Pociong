# Wersja 544: głos – „ile do przystanku?”, „kiedy dojedziemy do przystanku?”, „kiedy przystanek?” – droga i czas do najbliższego przystanku
# na trasie (z przystankiem przez Smolec), bez przystanku – podpowiedź, bez trasy – „Nie ma wyznaczonej trasy”; „kiedy dojedziemy” – nadal cel
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v544.html');VER=os.environ.get('VER','wersja 544')
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return [x for x in await pg.evaluate("()=>window.__sp.slice()") if not re.match(r'^(Za \d|Proszę |Teraz |Na rondzie|Zaraz )',x)]
async def drive_to(pg,to,via=None):
    js="(a)=>{tripFresh();F.to.pt={lat:a[0],lon:a[1],label:'Cel'};F.to.el.value='Cel';"+("F.via.pt={lat:a[2],lon:a[3],label:'Przystanek 1'};F.via.el.value='Przystanek 1';" if via else "")+"$('pick').style.display='flex';$('go').click()}"
    await pg.evaluate(js,list(to)+(list(via) if via else []))
    for _ in range(80):
        if await pg.evaluate("()=>!!route&&!window.planPend&&!window.planMap&&!window.preview"):return True
        if await pg.evaluate("()=>!!route&&!!window.planPend&&$('pick').style.display!=='none'"):await pg.evaluate("()=>{$('go').click()}")
        await pg.wait_for_timeout(300)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await say(pg,'ile do przystanku')
        t('bez trasy – „Nie ma wyznaczonej trasy”',r==['Nie ma wyznaczonej trasy'],r)
        ok=await drive_to(pg,(51.03,16.77))
        r=await say(pg,'ile do przystanku')
        t('trasa bez przystanków – podpowiedź',ok and r==['Na trasie nie ma przystanków. Powiedz na przykład „dodaj przystanek w Opolu”.'],(ok,r))
        await say(pg,'zakończ nawigację',900)
        ok=await drive_to(pg,(51.03,16.77),(51.074,16.89))
        e=await pg.evaluate("()=>{const v=(viaList||[])[0];if(!v)return null;const q=projRoute(route,v.lat,v.lon,0,route.pts.length-2);return {rem:q.along-(route.along||0),off:q.off}}")
        r=await say(pg,'ile do przystanku')
        t('trasa przez Smolec – „Do przystanku zostało/zostały … około … minut.”',ok and e is not None and len(r)==1 and re.match(r'^Do przystanku (zostało|zostały|został) .+ kilometr.*, około \d+ (minut|minuty)\.$|^Do przystanku (zostało|zostały|został) .+, około \d+ godzin',r[0]) is not None,(ok,e,r))
        if e and r:
            km=float(re.search(r'(\d+(?:,\d)?) kilometr',r[0]).group(1).replace(',','.')) if re.search(r'(\d+(?:,\d)?) kilometr',r[0]) else None
            t('… odległość zgodna z miejscem przystanku na trasie (±0,1 km)',km is not None and abs(km-e['rem']/1000)<=0.11,(km,e))
        r2=await say(pg,'kiedy dojedziemy do przystanku')
        t('„kiedy dojedziemy do przystanku” – to samo',r2==r,(r2,r))
        r3=await say(pg,'kiedy przystanek')
        t('„kiedy przystanek” – to samo',r3==r,(r3,r))
        r4=await say(pg,'kiedy dojedziemy')
        et=await pg.evaluate("()=>etaText()")
        t('„kiedy dojedziemy” – nadal czas dojazdu do celu',r4==[et],(r4,et))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
