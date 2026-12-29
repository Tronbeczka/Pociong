import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1]
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
async def main():
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}");await pg.wait_for_timeout(300)
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='charge');
          poi.push(Object.assign({id:'p1',kind:'fuel',name:'Czynna',oh:'24/7'},mk(A+120,25)));
          poi.push(Object.assign({id:'p2',kind:'fuel',name:'Zamknięta',oh:'Mo-Su 06:00-21:00'},mk(A+220,25)));
          poi.push(Object.assign({id:'p3',kind:'fuel',name:'Bez godzin'},mk(A+320,25)));
          poi.push(Object.assign({id:'p4',kind:'charge',name:'Ładowarka zamknięta',oh:'Mo-Fr 08:00-18:00'},mk(A+420,25)))}""")
        await pg.wait_for_timeout(600)
        r=await pg.evaluate("()=>({po:(drawSignsAll.po||[]).map(i=>[i.o&&i.o.name,Math.round(i.x),Math.round(i.y)]),proj:poi.filter(o=>o.name).map(o=>{const q=proj(o.lat,o.lon);return [o.name,q&&Math.round(q.x),q&&Math.round(q.y)]}),W:vpW(),H:vpH(),s:scaleCur})")
        print(json.dumps(r,ensure_ascii=False))
        await b.close()
asyncio.run(main())
