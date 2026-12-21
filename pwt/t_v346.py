# Wersja 346: tryb HUD w poziomie (844×390, 640×360) – odległość z ikoną, prędkość i komunikat w całości na ekranie, bez nakładania; w pionie jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v346.html');VER=os.environ.get('VER','wersja 346')
FIT="""()=>{const H=innerHeight,W=innerWidth,r=id=>$(id).getBoundingClientRect(),o={};
  for(const id of ['hudTop','hudSpd','hudU','hudMsg','hudSub']){const q=r(id);o[id]=q.height>0&&q.top>=0&&q.bottom<=H+1&&q.left>=-1&&q.right<=W+1}
  const a=r('hudMsg'),b=r('hudSpd'),c=r('hudTop');o.msgFree=a.top>=b.bottom-2&&a.top>=c.bottom-2;
  o.msg=$('hudMsg').textContent;return o}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((844,390),(640,360),(390,844)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==844:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{$('hudBtn').onclick()}");await pg.wait_for_timeout(900)
            await pg.evaluate("()=>{setBanner('bad','Pociąg za 40 s','Przejazd za 300 m')}");await pg.wait_for_timeout(700)
            r=await pg.evaluate(FIT)
            t(f'{W}×{H}: odległość, prędkość, jednostka, komunikat i dopisek w całości na ekranie',all(r[k] for k in ['hudTop','hudSpd','hudU','hudMsg','hudSub']),r)
            t(f'{W}×{H}: komunikat pod odległością i prędkością (bez nakładania), treść ostrzeżenia',r['msgFree'] and 'Pociąg za 40 s' in r['msg'],r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
