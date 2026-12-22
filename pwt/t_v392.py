# Wersja 392: pola przystanków w planerze zgodne z trasą – osiągnięty przystanek znika z pól (kolejna trasa już przez niego nie prowadzi),
# przystanek dodany w czasie jazdy pojawia się w polach (i zostaje po „Jedź”), „pomiń przystanek” czyści pole; nazwy przystanków w trasie
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v392.html');VER=os.environ.get('VER','wersja 392')
FEED="""(a)=>{const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ST="()=>({f:['via','via2','via3'].map(k=>F[k].el.value),pt:['via','via2','via3'].map(k=>F[k].pt?F[k].pt.label:null),vl:viaList.map(v=>v.label||'?'),rr:rerouting})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav&&dist(endPt.lat,endPt.lon,51.03,16.77)<300",timeout=40000)
        sp=await pg.evaluate("()=>{const q=routeAt(route,1500);return [q[0],q[1]]}")
        # przystanek z planera na trasie (1,5 km przed autem)
        await pg.evaluate("(q)=>{F.via.el.value='Rynek';F.via.pt={lat:q[0],lon:q[1],label:'Rynek'};$('pick').style.display='flex';$('go').click()}",sp)
        await settle(pg,"()=>viaList.length===1&&!rerouting&&!!route")
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        r=await pg.evaluate(ST)
        t('przystanek z planera w trasie z nazwą',r['vl']==['Rynek'] and r['f'][0]=='Rynek',r)
        pts=await pg.evaluate(PTS,{'from':0,'to':1700,'step':20})
        for k in range(0,len(pts),6):await pg.evaluate(FEED,{'pts':pts[k:k+6],'dt':1000,'v':12});await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(500);r=await pg.evaluate(ST)
        t('po dojechaniu do przystanku pole planera puste',r['vl']==[] and r['f']==['','',''] and r['pt']==[None,None,None],r)
        ok=await pg.evaluate("()=>planRoute()")
        await settle(pg,"()=>!rerouting")
        r=await pg.evaluate(ST)
        t('kolejne wyznaczenie trasy (np. „Jedź”) już bez osiągniętego przystanku',ok and r['vl']==[],r)
        # przystanek dodany w czasie jazdy
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await pg.evaluate("()=>{const al=route.along||0,q=routeAt(route,al+2500);pdAddStop({lat:q[0],lon:q[1]},'Orlen')}")
        await settle(pg,"()=>viaList.length===1&&!rerouting")
        r=await pg.evaluate(ST)
        t('przystanek dodany w czasie jazdy – w polu planera',r['vl']==['Orlen'] and r['f'][0]=='Orlen' and r['pt'][0]=='Orlen',r)
        ok=await pg.evaluate("()=>planRoute()")
        await settle(pg,"()=>!rerouting")
        r=await pg.evaluate(ST)
        t('… i zostaje po ponownym wyznaczeniu trasy (dotąd znikał)',ok and r['vl']==['Orlen'],r)
        await pg.evaluate("()=>{window.__sp=[]}")
        await pg.evaluate("()=>window.voiceCmd('pomiń przystanek')")
        await settle(pg,"()=>!rerouting&&viaList.length===0")
        await pg.wait_for_timeout(300);r=await pg.evaluate(ST);sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„pomiń przystanek” – pole planera puste, w odpowiedzi nazwa przystanku',r['f']==['','',''] and any(x.startswith('Pomijam przystanek: Orlen') for x in sp),(r,sp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
