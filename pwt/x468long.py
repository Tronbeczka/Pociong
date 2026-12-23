# długa jazda: ta sama trasa (ok. 26 km) N razy z rzędu w jednej sesji (po dojechaniu – nowa trasa), po każdym przejeździe pamięć JS (sterta po GC),
# liczba węzłów DOM, timerów nie liczymy; na końcu błędy JS i złapane (errNote). Użycie: python3 x468long.py APP [N]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 3
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def mem(pg,cdp):
    await cdp.send('HeapProfiler.collectGarbage');await pg.wait_for_timeout(300)
    hu=await cdp.send('Runtime.getHeapUsage')   # dokładnie (performance.memory w Chromium jest zaokrąglane)
    r=await pg.evaluate("()=>({dom:document.getElementsByTagName('*').length,xAll:xAll.size,gtr:Object.keys(typeof gTraj!=='undefined'?gTraj:{}).length})")
    r['heapMB']=round(hu['usedSize']/1048576,2);return r
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)])
        cdp=await pg.context.new_cdp_session(pg)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        print('start',await mem(pg,cdp),flush=True)
        for run in range(N):
            await fix(pg,51.1079,17.0385,30,0)
            await plan(pg,*DST)
            for _ in range(60):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3&&!window.planPend)"):break
                await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            L=await pg.evaluate("()=>route?route.len:0");a=20
            while a<L-30 and await pg.evaluate("()=>!!route"):
                v=30
                pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*9),'step':v})
                await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*10
                await pg.wait_for_timeout(120)
            await pg.wait_for_timeout(1500)
            # z powrotem na start (skok) – kolejna jazda tą samą trasą
            await pg.evaluate("()=>{try{if(route)$('closeNav').click()}catch(e){}}");await pg.wait_for_timeout(500)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
            print('po przejeździe',run+1,await mem(pg,cdp),flush=True)
        el=await pg.evaluate("()=>{try{return errLog.map(x=>x.s+' | '+x.m+' | '+x.w+' ×'+x.n)}catch(e){return ['(brak errLog)']}}")
        err=[l for l in logs if 'pageerror' in l or 'console.error' in l]
        print('błędy JS:',len(err));[print('   ',x[:200]) for x in err[:10]]
        print('złapane (errNote):',len(el));[print('   ',x[:220]) for x in el]
        await b.close()
asyncio.run(main())
