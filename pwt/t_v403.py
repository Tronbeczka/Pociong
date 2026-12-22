# Wersja 403: głos – pogoda („czy będzie padać”, „jaka temperatura”, „ile stopni”, „czy będzie ślisko”) i data („jaki dziś dzień”)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v403.html');VER=os.environ.get('VER','wersja 403')
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{wxNow={t:-3,kd:'śnieg'};wxTxt=''}")
        for ph in ['czy będzie padać','czy pada','jaka temperatura','ile stopni','czy będzie ślisko']:
            sp=await say(pg,ph)
            t(f'„{ph}” – pogoda',sp==['Teraz -3 stopnie, śnieg.'],sp)
        sp=await say(pg,'jaki dziś dzień');exp=await pg.evaluate("()=>'Dziś jest '+new Date().toLocaleDateString('pl-PL',{weekday:'long',day:'numeric',month:'long'})+'.'")
        t('„jaki dziś dzień” – dzień tygodnia i data',sp==[exp] and len(exp)>14,(sp,exp))
        sp=await say(pg,'którego dziś')
        t('„którego dziś” – data',sp==[exp],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
