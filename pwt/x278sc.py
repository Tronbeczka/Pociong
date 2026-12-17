# scenariusze: (a) postój 2 min na światłach z dryfem GPS (±12 m, losowy kierunek, prędkość 0–1 m/s) – czy aplikacja nie przelicza trasy, nie ostrzega
# fałszywie; (b) tunel – 40 s bez GPS w trakcie jazdy przed skrętem, potem pozycja wraca kawałek dalej; (c) korek: 5 min jazdy 0–3 m/s
import asyncio,sys,random
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1];TT='tt' in sys.argv[2:]
FEED="""(a)=>{try{if(!a.dr){dr=null;drOn=false}}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:q[3]!=null?q[3]:a.v,heading:q[2],accuracy:q[4]||5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ST="()=>({sid:route&&route.sid,al:route&&Math.round(route.along),off:route&&Math.round(route.off||0),txt:nav&&nav.txt,rr:rerouting,ban:$('big').textContent.slice(0,40)})"
async def main():
    random.seed(7)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)] if TT else None)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push([Math.round((route&&route.along)||0),t]);return o.apply(this,arguments)}}")
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        sid0=await pg.evaluate("()=>route.sid")
        pts=await pg.evaluate(PTS,{'from':20,'to':500,'step':20})
        for k in range(0,len(pts),6):await pg.evaluate(FEED,{'pts':pts[k:k+6],'dt':1000,'v':10});await pg.wait_for_timeout(80)
        # (a) postój z dryfem
        c=await pg.evaluate("()=>routeAt(route,500)")
        J=[]
        for i in range(120):
            J.append([c[0]+random.uniform(-12,12)/111195,c[1]+random.uniform(-12,12)/70000,random.uniform(0,360),random.uniform(0,1),random.choice([5,8,12,20])])
        for k in range(0,len(J),10):await pg.evaluate(FEED,{'pts':J[k:k+10],'dt':1000,'v':0});await pg.wait_for_timeout(80)
        print('(a) po postoju:',await pg.evaluate(ST),'nowa trasa' if await pg.evaluate("()=>route.sid")!=sid0 else 'ta sama trasa',flush=True)
        # (b) tunel: jazda do 1000 m, potem 40 s bez odczytów (zliczanie drogi), potem odczyt 600 m dalej
        pts=await pg.evaluate(PTS,{'from':520,'to':1000,'step':20})
        for k in range(0,len(pts),6):await pg.evaluate(FEED,{'pts':pts[k:k+6],'dt':1000,'v':14});await pg.wait_for_timeout(80)
        ahead=await pg.evaluate("()=>Math.max(0,(window.__T||0)-Date.now())")
        await pg.wait_for_timeout(int(ahead)+5000)
        s1=await pg.evaluate(ST);await pg.wait_for_timeout(15000);s2=await pg.evaluate(ST)
        print('(b) w tunelu:',s1,'→',s2,flush=True)
        pts=await pg.evaluate(PTS,{'from':1600,'to':1800,'step':20})
        await pg.evaluate("(a)=>{window.__T=Date.now()}")
        for k in range(0,len(pts),3):await pg.evaluate(FEED,{'pts':pts[k:k+3],'dt':1000,'v':14,'dr':1});await pg.wait_for_timeout(300)
        print('(b) po tunelu:',await pg.evaluate(ST),flush=True)
        # (c) korek: 5 min po 0–3 m/s
        a=1800.0;C=[]
        for i in range(300):
            v=random.choice([0,0,0.5,1,2,3]);a+=v
            C.append(a)
        for k in range(0,len(C),15):
            pts=[]
            for d in C[k:k+15]:
                q=await pg.evaluate("(d)=>{const p=routeAt(route,d),q=routeAt(route,d+6);return [p[0],p[1],bear(p[0],p[1],q[0],q[1])]}",d)
                pts.append(q+[random.choice([0,0.5,1,2,3]),5])
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':1});await pg.wait_for_timeout(60)
        print('(c) po korku:',await pg.evaluate(ST),flush=True)
        sp=await pg.evaluate("()=>window.__sp")
        print('== głos:')
        for al,tx in sp:print('  %6d %s'%(al,tx))
        print('błędy:',logs[:4])
        await b.close()
asyncio.run(main())
