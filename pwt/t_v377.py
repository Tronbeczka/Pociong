# Wersja 377: „Zanim ruszysz” – „Przykład ostrzeżenia” obok „Rozumiem” (w jednym rzędzie, na ekranie), pokazuje przykładowy alarm nad ekranem,
# po „Widzę” ekran zostaje; „Rozumiem” zamyka jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v377.html');VER=os.environ.get('VER','wersja 377')
GEO="""()=>{const d=$('introDemo'),o=$('introOk'),a=d.getBoundingClientRect(),b=o.getBoundingClientRect(),w=d.parentNode.getBoundingClientRect();const inV=q=>q.left>=0&&q.top>=0&&q.right<=innerWidth&&q.bottom<=innerHeight;
  const row=Math.abs(a.top-b.top)<2,stack=!row&&a.bottom<=b.top+1&&Math.abs(a.width-w.width)<2&&Math.abs(b.width-w.width)<2;
  return {row,stack,inV:inV(a)&&inV(b),ov:d.scrollWidth>d.clientWidth+1,wOk:row?b.width>=a.width:stack,intro:getComputedStyle($('intro')).display!=='none'}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((390,844),(640,360),(320,568)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','intro1':None})
            if W==390:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await pg.wait_for_timeout(1500)
            r=await pg.evaluate(GEO)
            exp='row' if W>H else 'stack'
            t(f'{W}×{H}: „Przykład ostrzeżenia” i „Rozumiem” – '+('obok siebie, „Rozumiem” szerszy' if exp=='row' else 'jeden pod drugim, „Rozumiem” na dole')+', na ekranie, napis się mieści',r['intro'] and r[exp] and r['inV'] and not r['ov'] and r['wOk'],r)
            if W==390:
                await pg.click('#introDemo');await pg.wait_for_timeout(700)
                q=await pg.evaluate("()=>({al:getComputedStyle($('alarm')).display!=='none',demo:$('alarm').classList.contains('demo'),intro:getComputedStyle($('intro')).display!=='none'})")
                t('dotknięcie – przykładowy alarm nad ekranem „Zanim ruszysz”',q['al'] and q['demo'] and q['intro'],q)
                await pg.click('#alOk');await pg.wait_for_timeout(500)
                q=await pg.evaluate("()=>({al:getComputedStyle($('alarm')).display!=='none',intro:getComputedStyle($('intro')).display!=='none'})")
                t('„Widzę” – alarm znika, „Zanim ruszysz” zostaje',not q['al'] and q['intro'],q)
                await pg.click('#introOk');await pg.wait_for_timeout(400)
                t('„Rozumiem” zamyka jak dotąd',await pg.evaluate("()=>getComputedStyle($('intro')).display==='none'&&localStorage.getItem('intro1')==='1'"))
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
