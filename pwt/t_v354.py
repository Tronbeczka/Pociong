# Wersja 354: polecenia głosowe ze znakami przestankowymi (jak z rozpoznawania mowy na iPhonie) działają tak samo jak bez nich;
# na ekranie dokładnie to, co usłyszała aplikacja
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v354.html');VER=os.environ.get('VER','wersja 354')
async def ask(pg,txt,ms=6000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','volNav':'6','volRoad':'6','volTrain':'6'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        for a,bq in (('Gdzie jestem?','gdzie jestem'),('Anuluj!','anuluj'),('Która godzina?','która godzina'),('Głośniej.','głośniej'),('Ciszej.','ciszej'),('Jedź do domu.','jedź do domu'),('Przejazd.','przejazd')):
            s1=await ask(pg,bq);s2=await ask(pg,a)
            import re as _re
            same=s1==s2 or (len(s1)==len(s2)==1 and _re.fullmatch(r'Jest \d\d:\d\d\.',s1[0]) is not None and _re.fullmatch(r'Jest \d\d:\d\d\.',s2[0]) is not None)   # godzina: na granicy minut odpowiedzi różnią się o minutę (poprawka testu, 25.12)
            t(f'„{a}” – jak „{bq}”',same and len(s1)>=1 and not any('Nie rozumiem' in x for x in s2),(s1,s2))
        r=await pg.evaluate("()=>{const L=[],el=$('micTo'),mo=new MutationObserver(()=>L.push(el.textContent));mo.observe(el,{childList:true,characterData:true,subtree:true});"
          "window.voiceCmd('Gdzie jestem?');return new Promise(res=>setTimeout(()=>{mo.disconnect();res(L)},400))}")
        t('na ekranie najpierw dokładnie to, co usłyszała aplikacja (ze znakiem zapytania)',len(r)>=1 and r[0]=='„Gdzie jestem?”',r)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(300)
        sp=await ask(pg,'Zamknij.')
        t('„Zamknij.” – zamyka listę „Przed nami”',sp==['Zamknięte'] and await pg.evaluate("()=>getComputedStyle($('stepList')).display==='none'"),sp)
        sp=await ask(pg,'Ile do celu?')
        t('„Ile do celu?” – czas i odległość do celu',len(sp)==1 and sp[0].startswith('Do celu'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
