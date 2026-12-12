# zgłoszenie (Android, Chrome): po obróceniu telefonu do poziomu i z powrotem mapa i przyciski w lewej górnej ćwiartce, nakładka (budynki, trasa) na cały ekran
# – strona pomniejszona (skala ok. 0,5). Odtworzenie: pionowo → poziomo → pionowo; skala strony, wymiary okna, elementy wystające poza ekran.
# argumenty: APP TAG [tryb: route/free] [noc 0/1]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];MODE=sys.argv[3] if len(sys.argv)>3 else 'route';NIGHT=len(sys.argv)>4 and sys.argv[4]=='1'
OUT='/tmp/shots/rot244';os.makedirs(OUT,exist_ok=True)
INF="""()=>{const vv=window.visualViewport,de=document.documentElement,b=document.body;
  const over=[];for(const e of document.querySelectorAll('body *')){const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;const r=e.getBoundingClientRect();if(!r.width&&!r.height)continue;
    if(r.right>de.clientWidth+2||r.bottom>de.clientHeight+2||r.left<-2||r.top<-2){if(e.closest('#view'))continue;over.push((e.id?'#'+e.id:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:''))+' '+[r.left,r.top,r.right,r.bottom].map(Math.round).join(','))}}
  return {scale:vv?Math.round(vv.scale*1000)/1000:null,vv:vv?[Math.round(vv.width),Math.round(vv.height)]:null,inner:[innerWidth,innerHeight],client:[de.clientWidth,de.clientHeight],scroll:[de.scrollWidth,de.scrollHeight],bscroll:[b.scrollWidth,b.scrollHeight],
    view:(()=>{const r=$('view').getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})(),mk:[mk.style.width,mk.style.height],rot:$('rot').clientWidth,over:over.slice(0,12),nOver:over.length}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=411,h=772,dpr=2.625,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        await goto(pg,51.1079,17.0385,hd=90,speed=8,zoom=1,tilt=50,wait=1500)
        if MODE=='route':
            await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(3000)
        r=await pg.evaluate(INF);print('pion 1',json.dumps(r),flush=True)
        await pg.screenshot(path=f'{OUT}/{TAG}_1pion.png')
        cdp=await pg.context.new_cdp_session(pg)
        async def orient(w,h,land):
            await cdp.send('Emulation.setDeviceMetricsOverride',{'width':w,'height':h,'deviceScaleFactor':2.625,'mobile':True,'screenOrientation':{'type':'landscapePrimary' if land else 'portraitPrimary','angle':90 if land else 0}})
            await pg.set_viewport_size({'width':w,'height':h})
        await orient(866,355,True);await pg.wait_for_timeout(2500)
        r=await pg.evaluate(INF);print('poziomo',json.dumps(r),flush=True)
        await pg.screenshot(path=f'{OUT}/{TAG}_2poz.png')
        await orient(411,772,False);await pg.wait_for_timeout(2500)
        r=await pg.evaluate(INF);print('pion 2',json.dumps(r),flush=True)
        await pg.screenshot(path=f'{OUT}/{TAG}_3pion.png')
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"),'logs',logs[:3])
        await b.close()
asyncio.run(main())
