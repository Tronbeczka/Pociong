# Wersja 363: „znajdź …” / „szukaj …” – najbliższe takie miejsce; odmiana „restaurację” → „restauracja”, „nocleg” → „hotel”; „znajdź parking/aptekę/toaletę”
# – jak dotąd (osobne polecenia)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v363.html');VER=os.environ.get('VER','wersja 363')
async def ask(pg,txt,ms=5000):
    await pg.evaluate("()=>{window.__sp=[];window.__gq=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate("()=>window.__gq.slice()")
STUB="""()=>{geocode=async q=>{window.__gq.push(q);return [{lat:last.lat+0.009,lon:last.lon,title:'Ulica – '+q.charAt(0).toUpperCase()+q.slice(1)+' Pod Lipami',sub:'Wrocław',label:q+' Pod Lipami'}]}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(STUB)
        for ph,q in (('znajdź nocleg','hotel'),('znajdź restaurację','restauracja'),('poszukaj pizzerii','pizzerii'),('szukaj bankomatu','bankomatu'),('znajdź mi najbliższą kawiarnię','kawiarnia'),('znajdź coś do jedzenia','restauracja')):
            sp,gq=await ask(pg,ph)
            t(f'„{ph}” – szukane „{q}”, odpowiedź „Najbliżej: …”',gq==[q] and len(sp)==1 and sp[0].startswith('Najbliżej:') and 'kilometr stąd' in sp[0],(gq,sp))
        n0=await pg.evaluate("()=>!!night")
        sp,gq=await ask(pg,'znajdź nocleg')
        t('„znajdź nocleg” nie przełącza trybu nocnego',await pg.evaluate("()=>!!night")==n0)
        for ph,pre in (('znajdź parking','Najbliższy parking'),('znajdź aptekę',None),('znajdź toaletę','Toalety')):
            sp,gq=await ask(pg,ph)
            t(f'„{ph}” – jak dotąd (osobne polecenie, bez ogólnego szukania „{ph.split()[1]}”)',ph.split()[1] not in gq and len(sp)>=1,(gq,sp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
