# Wersja 277: „Dojechaliśmy” tylko przy trasie – auto daleko obok końca trasy nie kończy prowadzenia; zwykły przyjazd jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v277.html');VER=os.environ.get('VER','wersja 277')
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
SPY="()=>{window.__sp=[];if(!window.__spO){window.__spO=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return window.__spO.apply(this,arguments)}}}"
async def start(p):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    return b,pg
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg=await start(p)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate(SPY)
        # auto 300 m obok końca trasy (skok pozycji – kilka odczytów, żeby filtr skoków je przyjął)
        q=await pg.evaluate("""()=>{const R=route,e=routeAt(R,R.len),a=routeAt(R,R.len-30),h=(bear(a[0],a[1],e[0],e[1])+90)*Math.PI/180,m=300;
          return [e[0]+m*Math.cos(h)/111195,e[1]+m*Math.sin(h)/(111195*Math.cos(e[0]*Math.PI/180))]}""")
        s0=await pg.evaluate("()=>route.sid")
        for k in range(12):
            await pg.evaluate(FEED,{'pts':[[q[0],q[1],0]],'dt':1000,'v':3});await pg.wait_for_timeout(150)
        st=await pg.evaluate("()=>({r:!!route,sp:window.__sp,ban:$('big').textContent,off:route&&Math.round(route.off),rem:route&&Math.round(route.len-route.along)})")
        t('auto 300 m obok końca trasy: bez „Jesteśmy na miejscu” (dawniej „Dojechaliśmy”), prowadzenie trwa',st['r'] and not any(x.startswith(('Dojechaliśmy','Jesteśmy na miejscu')) for x in st['sp']),st)
        await b.close()
        # zwykły przyjazd
        b,pg=await start(p)
        await pg.evaluate(SPY)
        L=await pg.evaluate("()=>route.len")
        pts=await pg.evaluate(PTS,{'from':L-400,'to':L-400,'step':20});la,lo,hh=pts[0]
        await goto(pg,la,lo,hd=hh,speed=10,zoom=1,tilt=50,wait=600)
        pts=await pg.evaluate(PTS,{'from':L-380,'to':L-5,'step':15})
        for k in range(0,len(pts),5):
            await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':1500,'v':10});await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(600)
        st=await pg.evaluate("()=>({r:!!route,sp:window.__sp})")
        t('przyjazd do celu na trasie: „Jesteśmy na miejscu” (od wersji 605), koniec prowadzenia',not st['r'] and any(x.startswith('Jesteśmy na miejscu') for x in st['sp']),st)
        await b.close()
    t.end()
asyncio.run(main())
