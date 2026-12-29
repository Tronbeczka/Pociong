# Wersja 268: „W pobliżu” w wyszukiwarce bez trasy – stacje paliw, ładowarki, parkingi wokół auta; „Prowadź”; pamięć wyników
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v268.html');VER=os.environ.get('VER','wersja 268')
OUT='/tmp/shots/v268';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def km(s):
    m=re.match(r'([\d,]+) (km|m)',s);v=float(m.group(1).replace(',','.'));return v*1000 if m.group(2)=='km' else v
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{window.__fo=0;const o=fetchOverpass;fetchOverpass=function(q){if(/around:6000/.test(q))window.__fo++;return o.apply(this,arguments)}}")
        q=await pg.evaluate("()=>{$('srchfab').click();return {h:($('srchAlong').querySelector('b.h')||{}).textContent,w:($('srchAlong').querySelector('small.wait')||{}).textContent,d:$('srchAlong').style.display}}")
        t('bez trasy: „W pobliżu” i „Szukam …” od razu',q['h']=='W pobliżu' and (q['w'] or '').startswith('Szukam') and q['d']=='block',q)
        for _ in range(40):
            n=await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ch button').length")
            if n:break
            await pg.wait_for_timeout(500)
        ch=await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ch button')].map(x=>x.textContent)")
        t('po wczytaniu: przyciski kategorii z liczbą miejsc (od 672 stacje paliw i apteki także z liczbą 0)',len(ch)>=1 and all(re.match(r'^(Stacje paliw|Ładowarki|Parkingi|Apteki) \d+$',x) for x in ch) and any(not x.endswith(' 0') for x in ch),ch)
        await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ch button')].find(x=>!/ 0$/.test(x.textContent)).click()")
        rows=await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ls>div')].map(r=>({b:r.querySelector('b').textContent,s:r.querySelector('small').textContent,a:r.querySelector('button').textContent}))")
        ds=[km(r['s'].split(' stąd')[0]) for r in rows]
        t('lista: najbliższe pierwsze, „… stąd”, przycisk „Prowadź”',rows and ds==sorted(ds) and all(r['a']=='Prowadź' and ' stąd' in r['s'] for r in rows),rows[:4])
        await pg.screenshot(path=f'{OUT}/t_near.png')
        # drugie otwarcie w tym samym miejscu – bez nowego zapytania
        await pg.evaluate("()=>pdClose()");await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>({n:window.__fo,c:$('srchAlong').querySelectorAll('.ch button').length})")
        t('ponowne otwarcie: wyniki z pamięci (jedno zapytanie)',q['n']==1 and q['c']==len(ch),q)
        # „Prowadź” – plan trasy do pierwszego miejsca
        await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ch button')].find(x=>!/ 0$/.test(x.textContent)).click()")
        exp=await pg.evaluate("()=>{const r=$('srchAlong').querySelector('.ls>div');const nm=r.querySelector('b').textContent;r.querySelector('button').click();return nm}")
        for _ in range(40):
            if await pg.evaluate("()=>!!(planRoute.r||route)"):break
            await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>({to:F.to.el.value,pt:!!F.to.pt,box:$('srchBox').style.display,pick:getComputedStyle($('pick')).display,r:!!(planRoute.r||route)})")
        t('„Prowadź”: plan trasy do wybranego miejsca',q['to']==exp and q['pt'] and q['box']=='none' and q['pick']!='none' and q['r'],(q,exp))
        await b.close()
    t.end()
asyncio.run(main())
