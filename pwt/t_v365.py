# Wersja 365: widok mapy głosem – „widok 2D”, „mapa płaska”, „widok z góry”, „wyłącz 3D” → 2D; „widok 3D”, „włącz 3D”, „trójwymiarowa” → 3D
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v365.html');VER=os.environ.get('VER','wersja 365')
async def ask(pg,txt,ms=4000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate("()=>({t:tiltDeg,l:$('tilt').textContent})")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        for ph,exp in (('widok 2D',0),('Widok 3D.',50),('mapa płaska',0),('włącz 3D',50),('widok z góry',0),('trójwymiarowa',50),('wyłącz 3D',0),('przełącz na 3D',50)):
            sp,r=await ask(pg,ph)
            t(f'„{ph}” → {"2D" if exp==0 else "3D"} (przycisk pokazuje następny tryb)',r['t']==exp and sp==['Widok '+('2D' if exp==0 else '3D')] and r['l']==('3D' if exp==0 else '3D+'),(sp,r))
        sp,r=await ask(pg,'jedź z góry')
        t('„jedź z góry” – nie zmienia widoku, „Nie rozumiem”',r['t']==50 and len(sp)==1 and sp[0].startswith('Nie rozumiem'),(sp,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
