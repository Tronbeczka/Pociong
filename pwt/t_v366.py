# Wersja 366: „Przed nami” – dotknięcie manewru pokazuje to miejsce na mapie (lot nad skrzyżowanie, widok z góry), przycisk powrotu wraca do jazdy
# z poprzednim nachyleniem; wiersze manewrów są przyciskami (klawiatura, czytnik)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v366.html');VER=os.environ.get('VER','wersja 366')
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((390,844),(844,390)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==390:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(400)
            r=await pg.evaluate("""()=>{const rows=[...$('stepList').querySelectorAll('.slL>div')],A=stepsAhead();let k=-1;for(let i=0;i<rows.length&&i<A.length;i++){if(A[i].k==='m'&&i>=1){k=i;break}}
              if(k<0)return {k};const q=routeAt(route,A[k].al),row=rows[k];window.__q=q;return {k,pv:row.classList.contains('pv'),role:row.getAttribute('role'),tab:row.tabIndex,txt:row.querySelector('b').textContent}}""")
            t(f'{W}×{H}: wiersz manewru jest przyciskiem (rola, tabulator)',r['k']>=1 and r['pv'] and r['role']=='button' and r['tab']==0,r)
            await pg.evaluate("(k)=>{[...$('stepList').querySelectorAll('.slL>div')][k].click()}",r['k']);await pg.wait_for_timeout(2600)
            q=await pg.evaluate("""()=>{const p=proj(__q[0],__q[1]),b=$('bar').getBoundingClientRect(),top=Math.max(uiTopLim||0,100);
              return {sl:getComputedStyle($('stepList')).display!=='none',ovw:!!ovw,free:freeCam,tilt:tiltDeg,x:p&&Math.round(p.x),y:p&&Math.round(p.y),W:innerWidth,top:Math.round(top),bot:Math.round(b.top),rc:getComputedStyle($('recenter')).display!=='none'}}""")
            t(f'{W}×{H}: po dotknięciu – lista zamknięta, kamera nad manewrem (na środku wolnego pola), widok z góry, przycisk powrotu',
              not q['sl'] and q['ovw'] and q['free'] and q['tilt']==0 and q['x'] is not None and abs(q['x']-q['W']/2)<45 and q['top']<q['y']<q['bot'] and q['rc'],q)
            await pg.evaluate("()=>{recenter()}");await pg.wait_for_timeout(2600)
            q=await pg.evaluate("()=>({ovw:!!ovw,free:freeCam,tilt:tiltDeg})")
            t(f'{W}×{H}: przycisk powrotu – z powrotem widok jazdy z poprzednim nachyleniem',not q['ovw'] and not q['free'] and q['tilt']==50,q)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
