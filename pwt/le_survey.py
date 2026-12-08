# przegląd: gdzie na kilku trasach przez Wrocław wersja 213 ostrzegałaby o kończącym się pasie (do ręcznej oceny)
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
import h
from h import *
from le_util import W
PAIRS=[((51.1095,17.03),(51.0650,17.0100)),((51.1250,16.9750),(51.1100,17.0600)),((51.0870,17.0670),(51.1360,17.0350)),((51.0550,16.9800),(51.1150,17.0300)),((51.1550,17.0050),(51.1000,17.0400)),((51.1000,16.9300),(51.1300,17.0600))]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=PAIRS[0][0][0],lon=PAIRS[0][0][1],app=os.environ.get('APP','/tmp/app/v213.html'))
        allr=[]
        for (A,B) in PAIRS:
            await pg.evaluate("()=>{try{endNav()}catch(e){}}")
            await goto(pg,A[0],A[1],hd=0,speed=0,zoom=None,tilt=50,wait=600)
            for k in range(3):await fix(pg,A[0],A[1],0,0);await pg.wait_for_timeout(300)
            await plan(pg,B[0],B[1])
            for _ in range(40):
                if await pg.evaluate("!!(route&&route.len>0)"):break
                await pg.wait_for_timeout(400)
            await pg.wait_for_timeout(1500)
            RL=await pg.evaluate("route?route.len:0")
            seen=[]
            al=0
            while al<RL:
                # auto w tym miejscu trasy: dane pasów i mapy dla okolicy wczytują się wokół auta
                q=await pg.evaluate("(d)=>{const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+8));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",al)
                await fix(pg,q[0],q[1],q[2],12)
                for _ in range(20):
                    if await pg.evaluate("!lnBusy&&!lnQ.length"):break
                    await pg.wait_for_timeout(300)
                await pg.wait_for_timeout(600)
                r=await pg.evaluate("""()=>{const R=route;LEX.key='';const L=leScan(R);return L.map(e=>{const p=routeAt(R,e.A),q1=routeAt(R,e.A-25),q2=routeAt(R,e.A+25),b1=routeAt(R,e.A-31),b2=routeAt(R,e.A+31);
                  const m1=lnMatch(q1[0],q1[1],bear(b1[0],b1[1],q1[0],q1[1]),9,false),m2=lnMatch(q2[0],q2[1],bear(q2[0],q2[1],b2[0],b2[1]),9,false);
                  return {A:Math.round(e.A),side:e.side,n1:e.n1,n2:e.n2,lat:+p[0].toFixed(6),lon:+p[1].toFixed(6),w1:m1?m1.w.id:null,w2:m2?m2.w.id:null}})}""")
                for e in r:
                    if not any(abs(e['A']-s['A'])<30 for s in seen):seen.append(e)
                al+=1000
            P('trasa',A,'→',B,round(RL),'m; ostrzeżenia:',len(seen))
            for e in seen:
                t1=W.get(e['w1'],({},))[0] if e['w1'] else {};t2=W.get(e['w2'],({},))[0] if e['w2'] else {}
                P('   ',e,'|',t1.get('highway'),t1.get('name'),'lanes',t1.get('lanes'),t1.get('turn:lanes',''),'→',t2.get('highway'),t2.get('name'),'lanes',t2.get('lanes'),t2.get('turn:lanes',''))
            allr+=seen
        P('razem',len(allr))
        await b.close()
asyncio.run(main())
