# przegląd błędów: cała trasa (ok. 26 km) z prowadzeniem, po drodze otwieranie list, wyszukiwarki, przeglądu trasy, HUD, przełączanie nocy i 2D/3D
# wypisuje wszystkie błędy JS (pageerror + console.error) z miejscem na trasie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v265.html'
NIGHT='night' in sys.argv[2:];TT='tt' in sys.argv[2:]   # tt – trasy z zastępnika TomTom (ttstub.py), jak u większości użytkowników
import ttstub
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ACTS=[
 ("lista","()=>{$('banner').click()}","()=>{stepListClose()}"),
 ("szukaj","()=>{$('srchfab').click()}","()=>{pdClose()}"),
 ("3D","()=>{$('tilt').click()}","()=>{$('tilt').click()}"),
 ("przegląd","()=>{$('ovBtn').click()}","()=>{$('ovBtn').click()}"),
 ("HUD","()=>{$('hudBtn').click()}","()=>{$('hudX').click()}"),
 ("noc","()=>{$('night').click()}","()=>{$('night').click()}"),
 ("tablica","()=>{const x=(route&&route.xs||[])[0];if(x)showBoard(x)}","()=>{$('xBoard').style.display='none'}"),
 ("gdzie jestem","()=>{if(window.showWhere)showWhere()}","()=>{const b=$('xBoardX');if(b)b.click()}"),
 ("szukaj w ustawieniach","()=>{$('setfab').click();if(window.setFind){setFind('głos');const r=document.querySelector('#sFindRes button');if(r)r.click()}}","()=>{closeSettings()}"),
]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)] if TT else None)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        L=await pg.evaluate("()=>route.len");print('trasa',round(L),'m','TomTom' if await pg.evaluate("()=>!!route.traffic||ttSt==='trasa OK'") else 'OSRM',flush=True)
        n0=len(logs);a=20;k=0;where=[]
        while a<L-30 and await pg.evaluate("()=>!!route"):
            v=14 if a<6000 or a>L-5000 else 30
            pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*9),'step':v})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*10
            await pg.wait_for_timeout(250)
            if k%4==0:
                nm,o,c=ACTS[(k//4)%len(ACTS)]
                try:
                    await pg.evaluate(o);await pg.wait_for_timeout(700);await pg.evaluate(c);await pg.wait_for_timeout(200)
                except Exception as e:logs.append('test: '+nm+': '+str(e)[:200])
            k+=1
            if len(logs)>n0:where.append((round(a),logs[n0:]));n0=len(logs)
        await pg.wait_for_timeout(1500)
        print('koniec: route',await pg.evaluate("()=>!!route"),'along',round(a))
        if len(logs)>n0:where.append(('koniec',logs[n0:]))
        seen=set()
        for w,l in where:
            for x in l:
                key=x[:140]
                if key in seen:continue
                seen.add(key);print('  przy',w,':',x)
        print('BŁĘDÓW:',sum(len(l) for _,l in where),'różnych:',len(seen))
        el=await pg.evaluate("()=>{try{return errLog.map(x=>x.s+' | '+x.m+' | '+x.w+' ×'+x.n)}catch(e){return ['(brak errLog)']}}")   # błędy złapane w aplikacji (errNote) – nie trafiają do konsoli
        print('ZŁAPANYCH (errNote):',len(el))
        for x in el:print('   ',x[:260])
        await b.close()
asyncio.run(main())
