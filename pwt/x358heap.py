# pamięć w długiej jeździe: trzy przejazdy tej samej trasy (ok. 26 km) z otwieraniem okien po drodze; po każdym – sprzątanie pamięci (GC) i pomiar
# sterty JS, liczby elementów strony i płócien; rosnąca sterta po każdym przejeździe = wyciek
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1]
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ACTS=[("()=>{$('banner').click()}","()=>{stepListClose()}"),("()=>{$('srchfab').click()}","()=>{pdClose()}"),("()=>{$('ovBtn').click()}","()=>{$('ovBtn').click()}"),
      ("()=>{$('hudBtn').click()}","()=>{$('hudX').click()}"),("()=>{if(window.showWhere)showWhere()}","()=>{const b=$('xBoardX');if(b)b.click()}")]
QO=[('Map',"""function(){let n=0,t=0,big=[];for(const m of this){n++;t+=m.size;if(m.size>3000){const it=m.entries().next().value;const k=it[0],v=it[1];big.push(m.size+':'+String(k).slice(0,30)+'=>'+(v&&v.constructor?v.constructor.name:typeof v)+(v&&typeof v==='object'?'{'+Object.keys(v).slice(0,6).join(',')+'}':''))}}return JSON.stringify({n,t,big:big.slice(0,30)})}"""),
    ('Set','function(){let n=0,t=0,big=[];for(const m of this){n++;t+=m.size;if(m.size>500)big.push(m.size)}return JSON.stringify({n,t,big:big.sort((a,b)=>b-a).slice(0,12)})}'),
    ('Array','function(){let n=0,t=0,big=[];for(const m of this){n++;t+=m.length;if(m.length>3000)big.push(m.length)}return JSON.stringify({n,t,big:big.sort((a,b)=>b-a).slice(0,12)})}'),
    ('Path2D','function(){return JSON.stringify({n:this.length})}'),
    ('Object','function(){return JSON.stringify({n:this.length})}')]
async def qo(cdp):
    out={}
    for nm,fn in QO:
        try:
            pr=await cdp.send('Runtime.evaluate',{'expression':nm+'.prototype','objectGroup':'qo'})
            ob=await cdp.send('Runtime.queryObjects',{'prototypeObjectId':pr['result']['objectId'],'objectGroup':'qo'})
            r=await cdp.send('Runtime.callFunctionOn',{'objectId':ob['objects']['objectId'],'functionDeclaration':fn,'returnByValue':True,'objectGroup':'qo'})
            out[nm]=r['result']['value']
        except Exception as e:out[nm]='err '+str(e)[:60]
        await cdp.send('Runtime.releaseObjectGroup',{'objectGroup':'qo'})
    return out
async def meas(pg,cdp):
    for _ in range(2):
        await cdp.send('HeapProfiler.collectGarbage');await pg.wait_for_timeout(400)
    h=await cdp.send('Runtime.getHeapUsage')
    d=await pg.evaluate("()=>({nodes:document.getElementsByTagName('*').length,canv:document.querySelectorAll('canvas').length,ls:JSON.stringify(localStorage).length})")
    return {'heapMB':round(h['usedSize']/1048576,1),**d}
async def drive(pg,logs):
    await pg.evaluate("()=>{window.__T=(window.__T||Date.now())+3600000}")   # powrót na start „godzinę później” – skok o 21 km w 1 s aplikacja słusznie odrzuca jako błąd GPS
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
    for attempt in range(3):
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        if await pg.evaluate("()=>!!route"):break
        print('  plan nieudany, próba',attempt+1,await pg.evaluate("()=>({banner:$('big').textContent+' / '+$('sub').textContent,rinfo:$('rinfo').textContent.slice(0,160),pick:getComputedStyle($('pick')).display,to:F.to.el.value,from:F.from.el.value,last:!!last})"),flush=True)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    L=await pg.evaluate("()=>route.len");a=20;k=0
    while a<L-30 and await pg.evaluate("()=>!!route"):
        v=30
        pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*9),'step':v})
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*10
        await pg.wait_for_timeout(150)
        if k%5==0:
            o,c=ACTS[(k//5)%len(ACTS)]
            try:await pg.evaluate(o);await pg.wait_for_timeout(400);await pg.evaluate(c)
            except Exception as e:logs.append('test: '+str(e)[:200])
        k+=1
    await pg.wait_for_timeout(2500)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)])
        cdp=await pg.context.new_cdp_session(pg)
        await pg.wait_for_timeout(1500)
        print('start',await meas(pg,cdp),flush=True)
        for i in range(3):
            await drive(pg,logs)
            print('po przejeździe',i+1,await meas(pg,cdp),flush=True)
            for k,v in (await qo(cdp)).items():print('   ',k,v,flush=True)
        print('błędy strony:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
