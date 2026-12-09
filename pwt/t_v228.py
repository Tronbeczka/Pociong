# Wersja 228: zdjęcia lotnicze (ortofotomapa) domyślną mapą.
# Pierwsze uruchomienie (pusta pamięć): zdjęcia włączone. Ktoś, kto miał je wyłączone: raz włączone (wersja 228), a gdy znów wyłączy – zostają wyłączone.
# APP=/tmp/app/v228.html VER="wersja 228" python3 t_v228.py
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v228.html');VER=os.environ.get('VER','wersja 228')
ST="()=>({on:ortoOn,cb:$('ortoCb').checked,ls:localStorage.getItem('ortoOn'),flag:localStorage.getItem('ortoDef228'),show:ortoShow,full:ortoFull,ver:$('ver').textContent})"
async def start(p,la,lo,ls):
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls=ls)
    await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
    await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        # 1) pierwsze uruchomienie – nic w pamięci
        b,pg,logs=await start(p,la,lo,{'ortoOn':None,'ortoDef228':None})
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1500);await G.waitHR(pg,40);await pg.wait_for_timeout(1500)
        r=await pg.evaluate(ST);P('pierwsze uruchomienie:',r)
        t(VER,r['ver']==VER)
        t('pierwsze uruchomienie: zdjęcia lotnicze włączone (przełącznik zaznaczony, zapamiętane)',r['on'] and r['cb'] and r['ls']=='true' and r['flag']=='true',r)
        t('pierwsze uruchomienie: na ekranie zdjęcia, nie rysowana mapa',r['show'] and r['full'],r)
        await pg.screenshot(path='/tmp/shots/v228_start.png')
        t('brak błędów strony (pierwsze uruchomienie)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # 2) ktoś miał zdjęcia wyłączone (wersja 227 i wcześniejsze) – raz włączone; wyłączenie potem zostaje zapamiętane
        b,pg,logs=await start(p,la,lo,{'ortoOn':'false','ortoDef228':None})
        r=await pg.evaluate(ST);P('wcześniej wyłączone:',r)
        t('wcześniej wyłączone: po aktualizacji raz włączone',r['on'] and r['cb'] and r['ls']=='true' and r['flag']=='true',r)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(500)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'}catch(e){return false}}",timeout=20000);await pg.wait_for_timeout(1500)
        r=await pg.evaluate(ST);P('wyłączone ponownie i przeładowanie:',r)
        t('wyłączone ponownie: po przeładowaniu zostają wyłączone (wybór zapamiętany)',not r['on'] and not r['cb'] and r['ls']=='false',r)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}");await pg.wait_for_timeout(500)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'}catch(e){return false}}",timeout=20000);await pg.wait_for_timeout(1500)
        r=await pg.evaluate(ST)
        t('włączone znów: po przeładowaniu włączone',r['on'] and r['cb'],r)
        t('brak błędów strony (wcześniej wyłączone)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # 3) kto już ma za sobą wersję 228 i wyłączył zdjęcia – zostają wyłączone (bez ponownego włączania)
        b,pg,logs=await start(p,la,lo,{'ortoOn':'false','ortoDef228':'true'})
        r=await pg.evaluate(ST);P('po wersji 228, wyłączone:',r)
        t('wyłączone już po wersji 228: zostają wyłączone',not r['on'] and not r['cb'],r)
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
