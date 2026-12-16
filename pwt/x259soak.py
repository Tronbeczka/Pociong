# jazda bez trasy wzdłuż drogi do Kątów (60 km/h, co 20 m): gdzie pojawia się „ostry zakręt”
import asyncio,sys,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];V=float(sys.argv[2]) if len(sys.argv)>2 else 16.7
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0,out=[];
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T});
    const on=$('sig').classList.contains('on'),tx=$('sigt').textContent;if(on&&/zakręt/.test(tx)){const c=route?curveAhead():curveAheadTrace(lastTrace,last);out.push([q[3],tx,lastTrace?Math.round(lastTrace.main.len):null,c&&Math.round(c.R),limV,route&&Math.round(route.along)])}}
  return out}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        L=cum[-1];print('len',round(L))
        la,lo,hh=at(20)
        await goto(pg,la,lo,hd=hh,speed=V,zoom=1,tilt=50,wait=1000)
        if len(sys.argv)>3 and sys.argv[3]=='route':
            await plan(pg,51.0300,16.7700)
            for _ in range(60):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
                await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){if(/zakręt/.test(t))window.__said.push(t);return o.apply(this,arguments)}}")
        d=20;res=[]
        while d<L-50:
            pts=[]
            for i in range(20):
                d+=V;la,lo,hh=at(d);pts.append([la,lo,hh,round(d)])
            r=await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':V})
            res+=r
            await pg.wait_for_timeout(300)   # mapa wektorowa dla nowego miejsca
            for _ in range(12):   # dane o drogach wokół (ograniczenia prędkości, ronda) – jak w prawdziwej jeździe, gdzie dochodzą w 1–2 s
                if await pg.evaluate("()=>!!(vecData&&vecData.spOk)"):break
                await pg.wait_for_timeout(500)
        seen={}
        for x in res:seen.setdefault(x[1][-25:],[]).append(x[0])
        print('okienka:',len(res))
        prev=None
        for x in res:
            if prev is None or x[0]-prev>100:print('  przy',x[0],'m:',x[1],'ślad',x[2],'R',x[3],'limV',x[4],'along',x[5])
            prev=x[0]
        print('zapowiedzi:',await pg.evaluate("()=>window.__said"))
        await b.close()
asyncio.run(main())
