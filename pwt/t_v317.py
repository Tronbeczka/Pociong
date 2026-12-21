# Wersja 317: „zakończ trasę” w czasie jazdy – koniec prowadzenia, GPS i ostrzeżenia działają dalej (dotąd jak ✕: GPS wyłączony, ekran startowy);
# „anuluj” / „koniec” – rezygnacja z polecenia (trasa zostaje); „zgłoś …” bez rodzaju – panel zgłoszeń; „zgłoś problem na drodze” – nie błąd aplikacji;
# w podglądzie trasy „zakończ trasę” – jak ✕
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v317.html');VER=os.environ.get('VER','wersja 317')
async def say(pg,txt,wait=500):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};window.__bb=0;const b=bbReport;bbReport=function(){window.__bb++;return b.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await say(pg,'zakończ trasę')
        t('bez trasy: „Nie ma wyznaczonej trasy”',sp==['Nie ma wyznaczonej trasy'],sp)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        t('jazda z trasą: GPS włączony',await pg.evaluate("()=>watchId!=null&&!window.preview"))
        for ph in ('anuluj','koniec','nieważne'):
            sp=await say(pg,ph)
            t('„'+ph+'”: „Dobrze.”, trasa zostaje (dotąd „anuluj” / „koniec” kończyły trasę)',sp==['Dobrze.'] and await pg.evaluate("()=>!!route&&!!nav&&watchId!=null"),sp)
        sp=await say(pg,'zgłoś')
        r=await pg.evaluate("()=>$('repSheet').style.display")
        t('„zgłoś”: panel zgłoszeń i podpowiedź',sp==['Co zgłosić? Wybierz na ekranie albo powiedz na przykład „zgłoś korek”.'] and r=='block',(sp,r))
        await pg.evaluate("()=>$('repCancel').click()")
        sp=await say(pg,'zgłoś problem na drodze')
        r=await pg.evaluate("()=>({s:$('repSheet').style.display,bb:window.__bb})")
        t('„zgłoś problem na drodze”: panel zgłoszeń, nie zgłoszenie błędu aplikacji',sp==['Co zgłosić? Wybierz na ekranie albo powiedz na przykład „zgłoś korek”.'] and r['s']=='block' and r['bb']==0,(sp,r))
        await pg.evaluate("()=>$('repCancel').click()")
        sp=await say(pg,'zgłoś błąd',800)
        t('„zgłoś błąd” – zgłoszenie błędu aplikacji jak dotąd',sp==['Zapisano zgłoszenie problemu'] and await pg.evaluate("()=>window.__bb")==1,sp)
        sp=await say(pg,'zakończ trasę',800)
        r=await pg.evaluate("()=>({route:!!route,nav:!!nav,w:watchId!=null,pick:$('pick').style.display,big:$('bar').dataset.ban,sub:$('sub').textContent})")
        t('„zakończ trasę” w czasie jazdy: koniec trasy, GPS dalej włączony, bez ekranu startowego',not r['route'] and not r['nav'] and r['w'] and r['pick']!='flex',r)
        t('… „Zakończono trasę. Ostrzeżenia o przejazdach działają dalej.”, na pasku „Trasa zakończona”',sp==['Zakończono trasę. Ostrzeżenia o przejazdach działają dalej.'] and r['big']=='Trasa zakończona',(sp,r))
        await fix(pg,51.1085,17.0392,30,10);await pg.wait_for_timeout(400)
        t('… pozycje z GPS dalej przetwarzane',await pg.evaluate("()=>Math.abs(last.lat-51.1085)<1e-6"))
        # podgląd trasy z wybranego startu – jak ✕
        await plan(pg,51.03,16.77,frm=(51.12,17.0))
        await pg.wait_for_function("()=>!!route&&window.preview",timeout=40000)
        sp=await say(pg,'koniec trasy',800)
        r=await pg.evaluate("()=>({route:!!route,pv:!!window.preview,pick:$('pick').style.display})")
        t('podgląd trasy: „koniec trasy” – jak ✕ (ekran startowy)',sp==['Zakończono trasę'] and not r['route'] and not r['pv'] and r['pick']=='flex',(sp,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
