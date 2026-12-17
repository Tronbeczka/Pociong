# Wersja 275: przystanek pominięty (auto za nim na trasie) – głos, pytanie, „Wróć do przystanku”; przystanek z dala od drogi osiągnięty na końcu drogi do niego
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v275.html');VER=os.environ.get('VER','wersja 275')
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTSR="(a)=>{const R=a.r==='0'?window.R0:route,out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(R,s),q=routeAt(R,Math.min(R.len,s+6)),r=routeAt(R,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
SPY="()=>{window.__sp=[];if(!window.__spO){window.__spO=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return window.__spO.apply(this,arguments)}}}"
ADD="""(m)=>{const R=window.R0,d=3000,a=routeAt(R,d-15),b=routeAt(R,d+15),q=routeAt(R,d),h=(bear(a[0],a[1],b[0],b[1])+90)*Math.PI/180;
  const o={lat:q[0]+m*Math.cos(h)/111195,lon:q[1]+m*Math.sin(h)/(111195*Math.cos(q[0]*Math.PI/180))};pdAddStop(o,'Stacja testowa');return o}"""
async def start(p):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.R0={pts:route.pts,cum:route.cum,len:route.len}}")
    pts=await pg.evaluate(PTSR,{'r':'0','from':20,'to':1800,'step':30})
    for k in range(0,len(pts),10):await pg.evaluate(FEED,{'pts':pts[k:k+10],'dt':1500,'v':20});await pg.wait_for_timeout(80)
    return b,pg
async def waitrr(pg):
    for _ in range(40):
        if await pg.evaluate("()=>!rerouting"):break
        await pg.wait_for_timeout(300)
async def main():
    t=T()
    async with async_playwright() as p:
        # 1) przystanek 300 m od drogi, kierowca jedzie dalej pierwotną drogą
        b,pg=await start(p)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate(ADD,300);await waitrr(pg)
        s1=await pg.evaluate("()=>({sid:route.sid,via:viaList.length})")
        t('przystanek dodany',s1['via']==1,s1)
        await pg.evaluate(SPY)
        a=1800;toast=None
        while a<4200:
            pts=await pg.evaluate(PTSR,{'r':'0','from':a,'to':a+180,'step':20})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':15});a+=200;await pg.wait_for_timeout(150)
            x=await pg.evaluate("()=>$('evToast').style.display==='block'?[$('evT1').textContent,$('evT2').textContent,[...$('evB').children].map(b=>b.textContent)]:null")
            if x and x[0]=='Pominięto przystanek':toast=x
        q=await pg.evaluate("()=>({via:viaList.length,sp:window.__sp})")
        t('minięty: „Pominięto przystanek. Prowadzę dalej do celu.” (raz), przystanek zdjęty z listy',q['via']==0 and q['sp'].count('Pominięto przystanek. Prowadzę dalej do celu.')==1,q)
        t('pytanie: „Pominięto przystanek – Stacja testowa” [Wróć do przystanku] [OK]',toast==['Pominięto przystanek','Stacja testowa',['Wróć do przystanku','OK']],toast)
        if toast:
            sid=await pg.evaluate("()=>route.sid")
            await pg.evaluate("()=>[...$('evB').children][0].click()");await waitrr(pg)
            q=await pg.evaluate("()=>({via:viaList.map(v=>v.label),sid:route.sid})")
            t('„Wróć do przystanku”: znów na liście, nowa trasa',q['via']==['Stacja testowa'] and q['sid']!=sid,q)
        await b.close()
        # 2) ten sam przystanek, kierowca jedzie nową trasą do niego (do końca drogi do przystanku) – osiągnięty, nie pominięty
        b,pg=await start(p)
        await pg.evaluate(ADD,300);await waitrr(pg)
        await pg.evaluate(SPY)
        L=await pg.evaluate("()=>{const q=projRoute(route,viaList[0].lat,viaList[0].lon,0,route.pts.length-2);return {al:Math.round(q.along),off:Math.round(q.off)}}")
        pts=await pg.evaluate(PTSR,{'r':'n','from':(await pg.evaluate("()=>route.along"))+20,'to':L['al']+400,'step':20})
        for k in range(0,len(pts),5):
            await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':1000,'v':10});await pg.wait_for_timeout(100)
        q=await pg.evaluate("()=>({via:viaList.length,sp:window.__sp})")
        t('dojazd do końca drogi do przystanku (%d m od niego): „Dojechaliśmy do przystanku…”, bez „Pominięto”'%L['off'],q['via']==0 and any(x.startswith('Dojechaliśmy do przystanku') for x in q['sp']) and not any(x.startswith('Pominięto') for x in q['sp']),(L,q))
        await b.close()
        # 3) przystanek na samej drodze – osiągnięty jak dotąd
        b,pg=await start(p)
        await pg.evaluate(ADD,0);await waitrr(pg)
        await pg.evaluate(SPY)
        al=await pg.evaluate("()=>route.along")
        pts=await pg.evaluate(PTSR,{'r':'n','from':al+20,'to':al+1600,'step':20})
        for k in range(0,len(pts),5):
            await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':1000,'v':12});await pg.wait_for_timeout(100)
        q=await pg.evaluate("()=>({via:viaList.length,sp:window.__sp})")
        t('przystanek przy drodze: „Dojechaliśmy do przystanku…”',q['via']==0 and any(x.startswith('Dojechaliśmy do przystanku') for x in q['sp']) and not any(x.startswith('Pominięto') for x in q['sp']),q)
        await b.close()
        # 4) przystanek 150 m od drogi bez dojazdu (trasa mija go w najbliższym punkcie) – osiągnięty w najbliższym punkcie, nie pominięty
        b,pg=await start(p)
        await pg.evaluate(SPY)
        X=await pg.evaluate("""()=>{const d=route.along+800,a=routeAt(route,d-15),b=routeAt(route,d+15),q=routeAt(route,d),h=(bear(a[0],a[1],b[0],b[1])+90)*Math.PI/180,m=150;
          viaList=[{lat:q[0]+m*Math.cos(h)/111195,lon:q[1]+m*Math.sin(h)/(111195*Math.cos(q[0]*Math.PI/180)),label:'Pole'}];viaPt=viaList[0];route.vaC=null;return d}""")
        c=await pg.evaluate("()=>{const q=projRoute(route,viaList[0].lat,viaList[0].lon,0,route.pts.length-2);return [Math.round(q.along),Math.round(q.off)]}")
        al=await pg.evaluate("()=>route.along")
        pts=await pg.evaluate(PTSR,{'r':'n','from':al+20,'to':X+600,'step':20})
        hit=None
        for k in range(len(pts)):
            await pg.evaluate(FEED,{'pts':pts[k:k+1],'dt':1500,'v':13});await pg.wait_for_timeout(40)
            if hit is None and await pg.evaluate("()=>viaList.length")==0:hit=await pg.evaluate("()=>Math.round(route.along)")
        q=await pg.evaluate("()=>({via:viaList.length,sp:window.__sp})")
        t('przystanek 150 m od drogi: osiągnięty w najbliższym punkcie trasy (±40 m), bez „Pominięto”',hit is not None and abs(hit-c[0])<=60 and any(x.startswith('Dojechaliśmy do przystanku') for x in q['sp']) and not any(x.startswith('Pominięto') for x in q['sp']),(c,hit,q))
        await b.close()
    t.end()
asyncio.run(main())
