# Wersja 344: alarm „Nadjeżdża pociąg” – w poziomie (640×360, 568×320) cały na ekranie, krzyż z boku nie zasłania treści; w pionie jak dotąd;
# nad otwartym okienkiem; ekran ładowania znika od razu przy alarmie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v344.html');VER=os.environ.get('VER','wersja 344')
FIT="""()=>{const H=innerHeight,W=innerWidth,r=s=>$('alarm').querySelector(s).getBoundingClientRect(),o={};
  for(const s of ['.lamps','.al1','.al2','.al3','#alOk']){const q=r(s);o[s]=q.top>=0&&q.bottom<=H&&q.left>=0&&q.right<=W}
  const x=r('.alx'),hit=s=>{const q=r(s);return !(x.right<=q.left||x.left>=q.right||x.bottom<=q.top||x.top>=q.bottom)};
  o.alxFree=!hit('.al2')&&!hit('#alOk')&&!hit('.al1');o.alxIn=x.top>=0&&x.bottom<=H;return o}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((640,360),(568,320),(320,568)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==640:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await pg.wait_for_timeout(1500)
            await pg.evaluate("()=>{$('alarmOn').checked=true;showAlarm(35,320,'t344')}");await pg.wait_for_timeout(400)
            r=await pg.evaluate(FIT)
            t(f'{W}×{H}: lampy, napis, sekundy, odległość i „Widzę” w całości na ekranie',all(r[k] for k in ['.lamps','.al1','.al2','.al3','#alOk']),r)
            t(f'{W}×{H}: krzyż przejazdu na ekranie i nie zasłania treści',r['alxFree'] and r['alxIn'],r)
            if W==640:
                await pg.evaluate("()=>{$('alOk').click();alarm.dis=null;voiceHelp()}");await pg.wait_for_timeout(300)
                await pg.evaluate("()=>{showAlarm(30,280,'t344b')}");await pg.wait_for_timeout(300)
                top=await pg.evaluate("()=>{const q=$('alOk').getBoundingClientRect(),e=document.elementFromPoint(q.left+q.width/2,q.top+q.height/2);return !!e&&(e===$('alOk')||$('alOk').contains(e))}")
                t('alarm nad otwartym okienkiem („Polecenia głosowe”) – „Widzę” na wierzchu',top)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
        # ekran ładowania
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        r=await pg.evaluate("()=>{const sp=$('splash');if(!sp)return 'brak';sp.classList.remove('out');$('alarmOn').checked=true;showAlarm(35,320,'t344c');return sp.classList.contains('out')}")
        t('ekran ładowania znika od razu przy alarmie',r is True or r=='brak',r)
        await b.close()
    t.end()
asyncio.run(main())
