# Wersja 358: ustawienia – „Wstecz” przy wpisanym wyszukiwaniu najpierw czyści wyszukiwanie, z działu otwartego z wyników wraca do wyników
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v358.html');VER=os.environ.get('VER','wersja 358')
ST="()=>{const S=$('settings');return {open:S.classList.contains('open'),cat:S.dataset.cat||'',find:S.classList.contains('sFinding'),q:$('sFind').value,res:document.querySelectorAll('#sFindRes button').length}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        for how in ('strzałka','Wstecz'):
            back=(lambda: pg.evaluate("()=>{$('setBack').click()}")) if how=='strzałka' else (lambda: pg.evaluate("()=>{history.back()}"))
            await pg.click('#setfab');await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{setFind('głos')}");await pg.wait_for_timeout(200)
            r0=await pg.evaluate(ST)
            await pg.evaluate("()=>{document.querySelector('#sFindRes button').click()}");await pg.wait_for_timeout(300)
            r1=await pg.evaluate(ST)
            await back();await pg.wait_for_timeout(450);r2=await pg.evaluate(ST)
            t(f'{how}: z działu otwartego z wyników – z powrotem do wyników',r0['find'] and r0['res']>0 and r1['cat']!='' and r2['open'] and r2['cat']=='' and r2['find'] and r2['q']=='głos',(r0,r1,r2))
            await back();await pg.wait_for_timeout(450);r3=await pg.evaluate(ST)
            t(f'{how}: przy wpisanym wyszukiwaniu – czyści wyszukiwanie, ustawienia otwarte',r3['open'] and not r3['find'] and r3['q']=='',r3)
            await back();await pg.wait_for_timeout(450);r4=await pg.evaluate(ST)
            t(f'{how}: następne – zamyka ustawienia',not r4['open'],r4)
            await pg.wait_for_timeout(400)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
