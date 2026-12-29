# Wersja 661: mapa w czasie jazdy – ikonka stacji / ładowarki / parkingu przy celu przygaszona (ok. 0,42), gdy miejsce będzie zamknięte w chwili dojazdu;
# czynne i bez godzin – zwykłe; po zmianie pory (po odświeżeniu pamięci) – znów zwykła; w legendzie „Znaki na mapie” – wyjaśnienie
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v661.html');VER=os.environ.get('VER','wersja 661')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
ALPHA="""()=>new Promise(res=>{window.__ic=[];const o=window.icPut;window.icPut=(sp,x,y)=>{window.__ic.push([x,y,mx.globalAlpha]);o(sp,x,y)};
  setTimeout(()=>{window.icPut=o;const P=drawSignsAll.po||[],out={};
    for(const it of P){if(!it.o||!it.o.name)continue;const h=window.__ic.filter(q=>Math.abs(q[0]-it.x)<.01&&Math.abs(q[1]-it.y)<.01);if(h.length)out[it.o.name]=Math.round(h[h.length-1][2]*100)/100}
    res(out)},400)})"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}");await pg.wait_for_timeout(300)
        await at(pg,'2027-01-11T21:50')
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='charge');
          poi.push(Object.assign({id:'p1',kind:'fuel',name:'Czynna',oh:'24/7'},mk(A+60,25)));
          poi.push(Object.assign({id:'p2',kind:'fuel',name:'Zamknięta',oh:'Mo-Su 06:00-21:00'},mk(A+110,25)));
          poi.push(Object.assign({id:'p3',kind:'fuel',name:'Bez godzin'},mk(A+160,25)));
          poi.push(Object.assign({id:'p4',kind:'charge',name:'Ładowarka zamknięta',oh:'Mo-Fr 08:00-18:00'},mk(A+210,25)))}""")
        await pg.wait_for_timeout(500)
        g=await pg.evaluate(ALPHA)
        t('o 21:50: zamknięte (stacja do 21:00, ładowarka do 18:00) – przygaszone 0,42; czynna i bez godzin – 1',g=={'Czynna':1,'Zamknięta':0.42,'Bez godzin':1,'Ładowarka zamknięta':0.42},g)
        if g.get('Zamknięta')!=0.42:   # bez przygaszania (wersja sprzed 661) – dalsze sprawdzenia nie mają sensu
            await b.close();t.end();return
        await at(pg,'2027-01-11T12:00')
        g1=await pg.evaluate(ALPHA)
        await pg.evaluate("()=>{for(const o of poi)o.ohS=null}")
        g2=await pg.evaluate(ALPHA)
        t('w południe: do 30 s z pamięci, potem wszystkie zwykłe',g1.get('Zamknięta')==0.42 and g2=={'Czynna':1,'Zamknięta':1,'Bez godzin':1,'Ładowarka zamknięta':1},(g1,g2))
        c=await pg.evaluate("()=>{const o=poi.find(x=>x.id==='p2');o.ohS=null;let n=0;const f=window.ohShut;window.ohShut=(a,b)=>{n++;return f(a,b)};for(let i=0;i<50;i++)poiShut(o);window.ohShut=f;return n}")
        t('pamięć wyniku: 50 wywołań – jedno sprawdzenie godzin',c==1,c)
        await pg.evaluate("()=>{clkOff=0}")
        await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(400)
        await pg.click('#setHome .setRow[data-cat=legend]');await pg.wait_for_timeout(500)
        L=await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#lgBody .lgRow')].map(r=>[r.querySelector('b').textContent,(r.querySelector('small')||{}).textContent||'']))")
        t('legenda: przygaszona stacja, ładowarka i parking – wyjaśnienie',L.get('Stacja paliw')=='Przygaszona – zamknięta, gdy dojedziemy (godziny z OpenStreetMap).' and L.get('Ładowarka do aut elektrycznych')=='Przygaszona – zamknięta, gdy dojedziemy.' and L.get('Parking','').endswith('Przygaszony – zamknięty, gdy dojedziemy.'),{k:L.get(k) for k in ('Stacja paliw','Ładowarka do aut elektrycznych','Parking')})
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
