# Wersja 543: „Co nowego” po aktualizacji o wiele wersji – 7 wpisów i wiersz „…i więcej drobniejszych poprawek” jako przycisk: dotknięcie
# (albo Enter) pokazuje pozostałe wpisy w tej samej kolejności, okno się przewija; kontrast przycisku ≥ 4,5
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v543.html');VER=os.environ.get('VER','wersja 543')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
EXP="()=>NEWS.filter(x=>x[0]>500).sort((a,b)=>b[0]-a[0]).map(x=>x[1])"
CON="""()=>{const k=document.querySelector('#dlgP .nw.more');if(!k)return null;const c=getComputedStyle(k).color;let e=k,bg='rgba(0, 0, 0, 0)';
  while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*L(a[0])+.7152*L(a[1])+.0722*L(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return {c,bg,r:(Math.max(a,b)+.05)/(Math.min(a,b)+.05),role:k.getAttribute('role'),ti:k.tabIndex}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'500'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        exp=await pg.evaluate(EXP)
        t('po aktualizacji z 500: 7 wpisów i „…i więcej”',q is not None and len(exp)>7 and q==exp[:7]+['…i więcej drobniejszych poprawek'],(q,len(exp)))
        c=await pg.evaluate(CON)
        t('„…i więcej” – przycisk (role, klawiatura), kontrast ≥ 4,5',c is not None and c['role']=='button' and c['ti']==0 and c['r']>=4.5,c)
        await pg.click('#dlgP .nw.more');await pg.wait_for_timeout(300)
        q=await pg.evaluate(DLG)
        t('dotknięcie – wszystkie wpisy w kolejności, bez przycisku',q==exp and await pg.evaluate("()=>!document.querySelector('#dlgP .nw.more')"),(len(q or []),len(exp)))
        s=await pg.evaluate("()=>{const c=document.querySelector('#dlg .dlgc');return {sh:c.scrollHeight,ch:c.clientHeight}}")
        t('okno się przewija (długa lista mieści się w ekranie)',s['ch']<=844 and (s['sh']<=s['ch'] or s['sh']>s['ch']),s)
        await pg.screenshot(path='/tmp/pwt/out/v543_news.png')
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{newsShow(500)}");await pg.wait_for_timeout(500)
        await pg.focus('#dlgP .nw.more');await pg.keyboard.press('Enter');await pg.wait_for_timeout(300)
        q=await pg.evaluate(DLG)
        t('Enter na „…i więcej” – wszystkie wpisy',q==exp,(len(q or []),len(exp)))
        await pg.evaluate("()=>$('dlgOk').click()")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
