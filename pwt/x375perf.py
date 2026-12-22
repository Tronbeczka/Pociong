# szybkość rysowania w czasie jazdy na „słabszym telefonie” (procesor spowolniony ×4): klatki na sekundę, czasy klatek, najcięższe warstwy
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1];RATE=float(sys.argv[2]) if len(sys.argv)>2 else 4;SECS=int(sys.argv[3]) if len(sys.argv)>3 else 60
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','season':'"off"'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        cdp=await pg.context.new_cdp_session(pg)
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
        await pg.evaluate("()=>{pfOn(true);window.__fr=[];let p=0;const f=t=>{if(p)window.__fr.push(t-p);p=t;if(window.__fr.length<100000)requestAnimationFrame(f)};requestAnimationFrame(f)}")
        a=20;v=14;t0=asyncio.get_event_loop().time()
        while asyncio.get_event_loop().time()-t0<SECS:
            pts=await pg.evaluate(PTS,{'from':a,'to':a+v,'step':v})
            await pg.evaluate(FEED,{'pts':pts[:1],'dt':1000,'v':v});a+=v
            await pg.wait_for_timeout(1000)
        r=await pg.evaluate("""()=>{const f=window.__fr.slice().sort((a,b)=>a-b),n=f.length,q=p=>f[Math.min(n-1,Math.floor(n*p))];const tot=window.__fr.reduce((a,b)=>a+b,0);
          const sec=[...PF.sec].sort((a,b)=>b[1]-a[1]).slice(0,12).map(([l,ms])=>l+': '+(ms/tot*100).toFixed(1)+'%');return {fps:+(n/(tot/1000)).toFixed(1),p50:+q(.5).toFixed(1),p95:+q(.95).toFixed(1),max:+f[n-1].toFixed(1),sec}}""")
        print('procesor ×%g, %d s:'%(RATE,SECS),r['fps'],'kl/s, p50',r['p50'],'ms, p95',r['p95'],'ms, max',r['max'],'ms')
        for x in r['sec']:print('  ',x)
        print('błędy:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
