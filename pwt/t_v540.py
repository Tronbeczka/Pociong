# Wersja 540: reguła „text-size-adjust: 100%” dla html (iPhone nie powiększa sam tekstu po obróceniu do poziomu); w Chromium – wartość
# z arkusza (o ile przeglądarka zna tę właściwość) albo sama reguła w stylach; układ w poziomie bez zmian (napisy w przyciskach)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v540.html');VER=os.environ.get('VER','wersja 540')
R="""()=>{let css=null;for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}for(const r of rs){if(r.selectorText==='html'&&r.style){const v=r.style.getPropertyValue('-webkit-text-size-adjust')||r.style.getPropertyValue('text-size-adjust');if(v)css=v}}}
  const raw=[...document.querySelectorAll('style')].some(s=>/html\\{-webkit-text-size-adjust:100%;text-size-adjust:100%\\}/.test(s.textContent));return {css,raw}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate(R)
        t('reguła html{text-size-adjust:100%} w stylach',r['raw'] and (r['css'] in (None,'100%')),r)
        o=await pg.evaluate("()=>[...document.querySelectorAll('#tilt,#spd,#bsub')].map(e=>({id:e.id,ok:e.scrollWidth<=e.clientWidth+1||getComputedStyle(e).overflow==='visible'}))")
        t('w poziomie (844×390) napisy mieszczą się w przyciskach i pasku',all(x['ok'] for x in o),o)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
