# zrzuty nowych elementów (lista „Przed nami”, „W pobliżu”, podpowiedź) – pion i poziom, dzień i noc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT='/tmp/shots/v272look';os.makedirs(OUT,exist_ok=True)
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def one(p,w,h,night,tag):
    b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,night=night,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    # „W pobliżu”
    await pg.evaluate("()=>$('srchfab').click()")
    for _ in range(30):
        if await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ch button').length"):break
        await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{const b=$('srchAlong').querySelector('.ch button');if(b)b.click();try{$('srchIn').blur()}catch(e){}}")
    await pg.wait_for_timeout(400);await pg.screenshot(path=f'{OUT}/{tag}_near.png')
    await pg.evaluate("()=>pdClose()")
    # lista
    await plan(pg,*DST)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    A=3000
    pts=await pg.evaluate(PTS,{'from':A,'to':A,'step':20});la,lo,hh=pts[0]
    await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=800)
    await pg.evaluate(FEED,{'pts':await pg.evaluate(PTS,{'from':A,'to':A+60,'step':20}),'dt':1500,'v':14})
    await pg.evaluate("""()=>{camRebuild=function(){};const al=route.along,P=d=>routeAt(route,al+d);
      const c=P(900);route.xs=[{id:'L1',lat:c[0],lon:c[1],br:'full'}];const eta=nowT()+routeT(route,routeCross(route.xs[0]).along)-routeT(route,al);
      xDepartures=function(x){return x.id==='L1'?[{t:eta+30,late:0,name:'IC',live:true}]:null};
      const k=P(1600);cams=[{id:1,lat:k[0],lon:k[1],dir:null,ms:'70',avg:false,role:''}];route.slRA=null;
      const n=route.pts.length-1,J=new Uint8Array(n);let i=0;while(i<n-1&&route.cum[i+1]<=al+2200)i++;for(let j=i;j<Math.min(n,i+30);j++)J[j]=3;route.jam=J}""")
    await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(500)
    await pg.screenshot(path=f'{OUT}/{tag}_list.png')
    await pg.evaluate("()=>stepListClose()")
    await pg.evaluate("()=>evToast('💡 Przed nami','Dotknij górnego paska, aby zobaczyć kolejne manewry, przejazdy kolejowe, fotoradary i korki na trasie.',null,9000)")
    await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/{tag}_hint.png')
    print(tag,'błędy:',logs[:3],flush=True)
    await b.close()
async def main():
    async with async_playwright() as p:
        for w,h,night,tag in [(390,844,False,'pd'),(844,390,False,'ld'),(390,844,True,'pn'),(844,390,True,'ln')]:
            await one(p,w,h,night,tag)
asyncio.run(main())
