# Wersja 340: ustawienia (320 px) – strzałka „›” w przyciskach odsunięta od tekstu (12 px, bez ściskania), długi tekst zawija się zamiast dotykać strzałki
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v340.html');VER=os.environ.get('VER','wersja 340')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>{const out=[];for(const k of ['data','about']){setCat(k);for(const b of document.querySelectorAll('#settings button.sec')){if(!b.offsetParent)continue;
            const a=getComputedStyle(b,'::after');if(a.content==='none')continue;out.push({t:b.textContent.trim().slice(0,30),pl:a.paddingLeft,fs:a.flexShrink,ov:b.scrollWidth>b.clientWidth+1})}}return out}""")
        t('przyciski ze strzałką: odstęp 12 px, strzałka się nie ściska',len(r)>=6 and all(x['pl']=='12px' and x['fs']=='0' for x in r),r[:4])
        t('… żaden tekst nie wychodzi poza przycisk',all(not x['ov'] for x in r),[x for x in r if x['ov']])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
