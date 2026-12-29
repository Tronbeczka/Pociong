# sonda wydajności: jazda po trasie (1 odczyt GPS na sekundę, w czasie rzeczywistym) z procesorem spowolnionym przez CDP;
# profil próbkujący (CDP Profiler) – funkcje z największym czasem własnym; klatki (requestAnimationFrame) – średnio i najdłuższe
import asyncio,sys,os,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v655.html'
RATE=float(sys.argv[2]) if len(sys.argv)>2 else 4
SECS=int(sys.argv[3]) if len(sys.argv)>3 else 40
NIGHT='night' in sys.argv[4:]
DST=(51.0300,16.7700)
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ONE="(q)=>{try{dr=null;drOn=false}catch(e){}window.__T=Math.max(window.__T||0,Date.now());onPos({coords:{latitude:q[0],longitude:q[1],speed:q[3],heading:q[2],accuracy:5},timestamp:window.__T})}"
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        L=await pg.evaluate("()=>route.len");print('trasa',round(L),'m',flush=True)
        v=14
        pts=await pg.evaluate(PTS,{'from':30,'to':min(L-50,30+v*(SECS+20)),'step':v})
        # rozgrzewka 10 s
        for q in pts[:10]:
            await pg.evaluate(ONE,[q[0],q[1],q[2],v]);await pg.wait_for_timeout(1000)
        cdp=await pg.context.new_cdp_session(pg)
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
        await pg.evaluate("()=>{window.__fr=[];let l=performance.now();const f=t=>{window.__fr.push(t-l);l=t;if(window.__frOn)requestAnimationFrame(f)};window.__frOn=1;requestAnimationFrame(f)}")
        await cdp.send('Profiler.enable');await cdp.send('Profiler.setSamplingInterval',{'interval':1000});await cdp.send('Profiler.start')
        for q in pts[10:10+SECS]:
            await pg.evaluate(ONE,[q[0],q[1],q[2],v]);await pg.wait_for_timeout(1000)
        prof=(await cdp.send('Profiler.stop'))['profile']
        fr=await pg.evaluate("()=>{window.__frOn=0;return window.__fr}")
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1})
        nodes={n['id']:n for n in prof['nodes']}
        dt=collections.Counter()
        samples=prof['samples'];deltas=prof['timeDeltas']
        for s,d in zip(samples,deltas):dt[s]+=d
        self_=collections.Counter()
        for nid,us in dt.items():
            cf=nodes[nid]['callFrame'];k=(cf['functionName'] or '(anon)')+':'+str(cf['lineNumber']+1)+('' if 'app' in cf['url'] or cf['url'].endswith('.html') else ' '+cf['url'].split('/')[-1][:30])
            self_[k]+=us
        tot=sum(self_.values())
        print(f'próbki: {len(samples)}, razem {tot/1e6:.1f} s (CPU ×{RATE})')
        for k,us in self_.most_common(30):print(f'{us/1e3:9.0f} ms {100*us/tot:5.1f}%  {k}')
        fr=[x for x in fr[1:] if x>0]
        if fr:
            fr.sort();n=len(fr)
            print(f'klatki: {n} w {SECS} s → {n/SECS:.1f}/s; mediana {fr[n//2]:.1f} ms, 90% {fr[int(n*.9)]:.1f} ms, 99% {fr[int(n*.99)]:.1f} ms, max {fr[-1]:.0f} ms; >50 ms: {sum(1 for x in fr if x>50)}')
        err=[l for l in logs if 'pageerror' in l];print('błędy:',err[:3])
        await b.close()
asyncio.run(main())
