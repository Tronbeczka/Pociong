# prostokąty elementów w podglądzie trasy na mapie (wersja 423) – kolizje paska „Wróć do planera / Jedź” z przyciskami
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
SIZES=[(844,390),(667,375),(740,360),(932,430),(390,844),(360,640),(320,568)]
async def main():
    async with async_playwright() as p:
        for (w,h) in SIZES:
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(60):
                if await pg.evaluate("()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')"):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(500)
            await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{const out={};const R=e=>{const q=e.getBoundingClientRect();return [Math.round(q.left),Math.round(q.top),Math.round(q.right),Math.round(q.bottom)]};
              const bar=$('pkMapBar').getBoundingClientRect();out.pkMapBar=R($('pkMapBar'));
              const hits=[];for(const e of document.querySelectorAll('body *')){if(e.closest('#pkMapBar')||e.closest('#map'))continue;const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity===0)continue;
                if(!(cs.position==='fixed'||cs.position==='absolute'))continue;const q=e.getBoundingClientRect();if(q.width<8||q.height<8)continue;
                const ix=Math.min(q.right,bar.right+6)-Math.max(q.left,bar.left-6),iy=Math.min(q.bottom,bar.bottom+6)-Math.max(q.top,bar.top-6);
                if(ix>0&&iy>0)hits.push((e.id||e.className||e.tagName)+':'+R(e).join(','))}
              out.hits=hits;out.bar=R($('bar'));return out}""")
            print(w,h,json.dumps(r,ensure_ascii=False))
            await b.close()
asyncio.run(main())
