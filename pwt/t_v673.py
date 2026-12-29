# Wersja 673: podgląd miejsca poziomo przy największym interfejsie – pigułka godzin w wersji skróconej (sama ikonka w kolorze stanu) zamiast znikać:
# obok „Prowadź tutaj”, bez nachodzenia na przyciski i górny pasek, napis dla czytnika ekranu, dotknięcie – tydzień; pionowo – pełna pigułka jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
from ohdlg import DLG
APP=os.environ.get('APP','/tmp/app/v673.html');VER=os.environ.get('VER','wersja 673')
P="""()=>{const e=$('brwOh'),cs=getComputedStyle(e),r=e.getBoundingClientRect(),tx=e.querySelector('.tx');
  const ov=['brwGo','brwFav','brwBack','banner'].filter(id=>{const q=$(id);if(!q||getComputedStyle(q).display==='none')return false;const b=q.getBoundingClientRect();return Math.min(r.right,b.right)-Math.max(r.left,b.left)>1&&Math.min(r.bottom,b.bottom)-Math.max(r.top,b.top)>1});
  const n=x=>(x||'').replace(/\u00a0/g,' ');return {d:e.style.display,v:cs.visibility,cmp:e.classList.contains('cmp'),c:e.className,txt:tx?getComputedStyle(tx).display:null,al:n(e.getAttribute('aria-label')),t:n(e.textContent),ov,in:r.left>=0&&r.right<=innerWidth&&r.top>=0&&r.bottom<=innerHeight,w:Math.round(r.width)}}"""
async def one(p,w,h,ui,first=False):
    b,pg,logs=await launch(p,w=w,h=h,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','uiSize':ui})
    v=await pg.evaluate("()=>$('ver').textContent") if first else None
    await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=600)
    await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",'2026-12-28T21:00')
    await pg.evaluate("()=>{enterBrowse({title:'Apteka',sub:'',label:'Apteka, Wrocław',lat:51.11,lon:17.03,oh:'Mo-Fr 08:00-20:00'})}");await pg.wait_for_timeout(1800)
    r=await pg.evaluate(P)
    d=None
    if r['v']!='hidden':
        bx=await pg.evaluate("()=>{const r=$('brwOh').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}")
        await pg.mouse.click(bx[0],bx[1]);await pg.wait_for_timeout(300);d=await pg.evaluate(DLG)
    err=[l for l in logs if 'pageerror' in l]
    await pg.screenshot(path=f'/tmp/shots/v673_{w}x{h}_ui{ui}.png')
    await b.close()
    return v,r,d,err
async def main():
    t=T()
    async with async_playwright() as p:
        v,r,d,err=await one(p,844,390,'2',True)
        t('wersja',v==VER)
        t('poziomo, największy interfejs: pigułka widoczna w wersji skróconej (sama ikonka, czerwona)',r['d']=='flex' and r['v']!='hidden' and r['cmp'] and r['txt']=='none' and 'off' in r['c'],r)
        if not r['cmp']:
            t.end();return
        t('bez nachodzenia na przyciski i górny pasek, w ekranie',r['ov']==[] and r['in'],r)
        t('dla czytnika ekranu pełny napis; treść jak dotąd',r['al']=='Zamknięte – otwarcie jutro o 08:00 – godziny otwarcia w całym tygodniu' and r['t']=='Zamknięte – otwarcie jutro o 08:00',r)
        t('dotknięcie – okno „Godziny otwarcia”',d is not None and d['t']=='Godziny otwarcia',d)
        for w,h,ui in ((390,844,'0'),(844,390,'0'),(320,568,'0')):
            v,r,d,e2=await one(p,w,h,ui)
            t(f'{w}×{h} rozmiar {ui}: pełna pigułka (bez skrócenia), bez nachodzenia',r['d']=='flex' and r['v']!='hidden' and not r['cmp'] and r['txt']!='none' and r['ov']==[],r)
            err+=e2
        t('bez błędów strony',not err,err[:3])
    t.end()
asyncio.run(main())
