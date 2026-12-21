# Wersja 347: „Zanim ruszysz” – gdy punkty się nie mieszczą: podpowiedź „Przewiń, aby przeczytać wszystkie punkty” i zanikanie u dołu, znikają po
# przewinięciu do końca; w poziomie dwie kolumny; gdy wszystko się mieści – bez podpowiedzi
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v347.html');VER=os.environ.get('VER','wersja 347')
ST="()=>{const C=$('intro').querySelector('.card'),U=C.querySelector('ul'),m=C.querySelector('.imore');return {vis:getComputedStyle($('intro')).display,more:C.classList.contains('more'),hint:!!m&&getComputedStyle(m).display!=='none',over:U.scrollHeight>U.clientHeight+6,cols:getComputedStyle(U).gridTemplateColumns.split(' ').filter(Boolean).length,n:U.children.length}}"
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((640,360),(390,844),(320,568)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','intro1':None})
            if W==640:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await pg.wait_for_timeout(1500)
            r=await pg.evaluate(ST)
            t(f'{W}×{H}: ekran „Zanim ruszysz” przy pierwszym uruchomieniu',r['vis']=='flex' and r['n']>=6,r)
            t(f'{W}×{H}: podpowiedź przewijania wtedy i tylko wtedy, gdy lista się nie mieści',r['more']==r['over'] and r['hint']==r['over'],r)
            if W==640:
                t('640×360: lista się nie mieści – podpowiedź widoczna; dwie kolumny',r['over'] and r['hint'] and r['cols']==2,r)
                await pg.evaluate("()=>{const U=$('intro').querySelector('.card ul');U.scrollTop=U.scrollHeight}");await pg.wait_for_timeout(300)
                r=await pg.evaluate(ST)
                t('… po przewinięciu do końca podpowiedź znika',not r['more'] and not r['hint'],r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
