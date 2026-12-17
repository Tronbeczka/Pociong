# Wersja 272: jazda trasą pod prąd (druga jezdnia, zawrócenie) – nowa trasa; jazda równoległą jezdnią w tym samym kierunku – bez zmian; lista w poziomie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v272.html');VER=os.environ.get('VER','wersja 272')
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
# punkty wzdłuż trasy od a.from do a.to (także wstecz), przesunięte o a.side metrów w lewo (−) lub w prawo (+) od kierunku trasy; kierunek jazdy zgodny z ruchem punktów
PTS="""(a)=>{const out=[],sg=a.to>=a.from?1:-1;for(let s=a.from;sg>0?s<=a.to+.1:s>=a.to-.1;s+=sg*a.step){
  const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6)),rb=bear(r[0],r[1],q[0],q[1]),h=(rb+90)*Math.PI/180,m=a.side||0;
  out.push([p[0]+m*Math.cos(h)/111195,p[1]+m*Math.sin(h)/(111195*Math.cos(p[0]*Math.PI/180)),sg>0?rb:(rb+180)%360])}return out}"""
SPY="()=>{window.__sp=[];if(!window.__spO){window.__spO=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return window.__spO.apply(this,arguments)}}}"
async def drive(pg,a0,a1,side=0,v=14,step=20,each=None):
    pts=await pg.evaluate(PTS,{'from':a0,'to':a1,'step':step,'side':side});res=[]
    for k in range(len(pts)):
        await pg.evaluate(FEED,{'pts':pts[k:k+1],'dt':int(1000*step/v),'v':v});await pg.wait_for_timeout(60)
        if each:res.append(await pg.evaluate(each))
    return res
async def fresh(p):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,*DST)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await drive(pg,20,2000,v=20,step=40)
    return b,pg
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg=await fresh(p)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # 1) równoległa jezdnia w tym samym kierunku (25 m w prawo) – to nie zjechanie
        s0=await pg.evaluate("()=>route.sid")
        await drive(pg,2000,2400,side=25)
        q=await pg.evaluate("()=>({sid:route.sid,al:Math.round(route.along)})")
        t('równoległa jezdnia w tym samym kierunku: bez nowej trasy',q['sid']==s0 and q['al']>2300,q)
        # 2) krótka nawrotka GPS (40 m wstecz) i dalej do przodu – bez nowej trasy
        await drive(pg,2400,2360,side=-20);await drive(pg,2380,2600)
        q=await pg.evaluate("()=>route.sid")
        t('chwilowy kierunek przeciwny (40 m) – bez nowej trasy',q==s0,q)
        # 3) druga jezdnia pod prąd (20 m w lewo, wstecz trasy) – nowa trasa po ok. 60 m
        await pg.evaluate(SPY)
        st=await drive(pg,2600,2300,side=-20,each="()=>({sid:route.sid,rr:rerouting})")
        k=next((i for i,x in enumerate(st) if x['rr'] or x['sid']!=s0),None)
        sp=await pg.evaluate("()=>window.__sp")
        t('pod prąd drugą jezdnią: „Szukam nowej trasy” po ok. 60–100 m',k is not None and 3<=k<=5 and 'Szukam nowej trasy' in sp,(k,st[:7],sp[:3]))
        for _ in range(20):
            if await pg.evaluate("()=>!rerouting"):break
            await pg.wait_for_timeout(300)
        t('… i nowa trasa',await pg.evaluate("()=>route.sid")!=s0)
        await b.close()
        # 4) lista „Przed nami” w poziomie – panel po lewej
        b,pg,logs=await launch(p,w=844,h=390,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>{const e=$('stepList');e.style.animation='none';const r=e.getBoundingClientRect(),bn=$('banner').getBoundingClientRect();return [Math.round(r.left),Math.round(r.width),Math.round(bn.width),getComputedStyle(e).display]}")
        t('w poziomie: panel po lewej, szerokości banera',q[0]==0 and abs(q[1]-q[2])<=1 and 480<=q[1]<=500 and q[3]=='flex',q)
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>{const r=$('stepList').getBoundingClientRect();return [Math.round(r.left),Math.round(r.width)]}")
        t('w pionie: cała szerokość',q==[0,390],q)
        await pg.evaluate("()=>{document.body.classList.add('ui1')}");await pg.wait_for_timeout(100)
        q=await pg.evaluate("()=>getComputedStyle($('stepList')).zoom")
        t('większe napisy (ui1): lista powiększona jak baner',q in('1.15',1.15),q)
        await b.close()
    t.end()
asyncio.run(main())
