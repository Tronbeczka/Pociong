# Wersja 424: obrót telefonu przy widoku całej trasy (trasa na mapie z planera, przegląd trasy w czasie jazdy) – widok dopasowany od nowa
# do nowego kształtu ekranu; po ręcznym przybliżeniu – bez zmian; trasa na mapie z planera: dotknięcie dolnego paska pokazuje całą trasę
# z trasami do wyboru (bez przełączania na auto i bez powrotu do auta po 16 s)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v424.html');VER=os.environ.get('VER','wersja 424')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
RECT="(id)=>{const e=$(id);if(!e)return null;const q=e.getBoundingClientRect();return q.width>0&&q.height>0?[q.left,q.top,q.right,q.bottom]:null}"
# zasięg na ekranie wszystkich tras (wybranej i do wyboru) albo pozostałej części trasy (od auta)
BOX="""(rest)=>{const L=rest?[{geometry:{coordinates:route.pts.slice(Math.max(0,route.idx|0)).map(q=>[q[1],q[0]])}}]:(planRoute.alts&&planRoute.alts.length>1?planRoute.alts:[planRoute.r]);
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9,n=0;for(const r of L)for(const c of r.geometry.coordinates){const q=proj(c[1],c[0]);if(!q)continue;n++;x0=Math.min(x0,q.x);x1=Math.max(x1,q.x);y0=Math.min(y0,q.y);y1=Math.max(y1,q.y)}
  return {x0,y0,x1,y1,n,W:innerWidth,H:innerHeight}}"""
CAM="()=>({ovw:!!ovw,due:ovwDue>0,glide:!!panGlide,free:!!freeCam,pm:!!window.planMap,s:scaleCur})"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')")
def inside(b,m=2):
    return b['n']>10 and b['x0']>=-m and b['y0']>=-m and b['x1']<=b['W']+m and b['y1']<=b['H']+m
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        ok=await preview(pg)
        await pg.click('#pkMap');await pg.wait_for_timeout(2200)
        c0=await pg.evaluate(CAM);b0=await pg.evaluate(BOX,False)
        t('trasa na mapie (pion): cała trasa z trasami do wyboru na ekranie, widok przypięty',ok and c0['pm'] and c0['ovw'] and inside(b0),(ok,c0,b0))
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(2600)
        c1=await pg.evaluate(CAM);b1=await pg.evaluate(BOX,False);bar=await pg.evaluate(RECT,'pkMapBar');bb=await pg.evaluate(RECT,'bar')
        t('obrót do poziomu: widok dopasowany od nowa – cała trasa na ekranie, w wolnym pasie na prawo od dolnego paska i przycisków',c1['pm'] and c1['ovw'] and inside(b1) and bool(bar) and bool(bb) and b1['x0']>bar[2] and b1['x0']>bb[2],(c1,b1,bar,bb))
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(2600)
        c2=await pg.evaluate(CAM);b2=await pg.evaluate(BOX,False);bar=await pg.evaluate(RECT,'pkMapBar');tp=await pg.evaluate(RECT,'top')
        t('powrót do pionu: znów cała trasa na ekranie, pod banerem i nad przyciskami',c2['pm'] and c2['ovw'] and inside(b2) and bool(bar) and bool(tp) and b2['y1']<bar[1] and b2['y0']>tp[3],(c2,b2,bar,tp))
        await pg.evaluate("()=>{$('zin').click()}");await pg.wait_for_timeout(900)
        z=await pg.evaluate(CAM)
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(2200)
        c3=await pg.evaluate(CAM)
        t('po ręcznym przybliżeniu obrót nie zmienia widoku (bez lotu, bez przypięcia)',not z['ovw'] and not c3['ovw'] and not c3['glide'] and c3['free'],(z,c3))
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(1200)
        await pg.evaluate("()=>{$('bmid').click()}");await pg.wait_for_timeout(2200)
        c4=await pg.evaluate(CAM);b4=await pg.evaluate(BOX,False);lb=await pg.evaluate("()=>[(window.__altLb||[]).length,(planRoute.alts||[]).length]")
        t('dotknięcie dolnego paska: cała trasa z trasami do wyboru, bez powrotu do auta',c4['pm'] and c4['ovw'] and not c4['due'] and inside(b4) and (lb[1]<2 or lb[0]==lb[1]),(c4,b4,lb))
        await pg.evaluate("()=>{$('bmid').click()}");await pg.wait_for_timeout(1500)
        c5=await pg.evaluate(CAM)
        t('drugie dotknięcie – nadal cała trasa (nie auto)',c5['pm'] and c5['ovw'] and c5['free'],c5)
        await pg.click('#pkMapGo');await pg.wait_for_timeout(1200)
        await pg.evaluate("()=>routeOverview()");await pg.wait_for_timeout(2200)
        d0=await pg.evaluate(CAM)
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(2600)
        d1=await pg.evaluate(CAM);bd=await pg.evaluate(BOX,True)
        t('przegląd trasy w jeździe + obrót: pozostała trasa na ekranie, powrót do auta nadal zaplanowany',d0['ovw'] and d0['due'] and not d1['pm'] and d1['ovw'] and d1['due'] and inside(bd),(d0,d1,bd))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
