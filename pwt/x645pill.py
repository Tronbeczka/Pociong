# sonda: pigułka godzin otwarcia (#brwOh) w podglądzie miejsca – poziomo, mały ekran, powiększony interfejs (ui2): czy nie nachodzi na inne elementy
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v645.html'
OUT='/tmp/shots/x645';os.makedirs(OUT,exist_ok=True)
CHK="""()=>{const e=$('brwOh');if(!e||e.style.display==='none'||getComputedStyle(e).visibility==='hidden')return {hidden:true,go:(()=>{const g=$('brwGo').getBoundingClientRect(),bn=$('banner').getBoundingClientRect();return {goTop:Math.round(g.top),banBottom:Math.round(bn.bottom)}})()};const r=e.getBoundingClientRect();
  const ids=['brwGo','brwFav','brwBack','banner','bar','speed','srchfab','micfab','zoomin','zoomout','tilt','recenter','compass','gear','repfab','sndfab'];
  const hit=[];for(const id of ids){const x=$(id);if(!x)continue;const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden')continue;const q=x.getBoundingClientRect();if(!q.width)continue;
    const ox=Math.min(r.right,q.right)-Math.max(r.left,q.left),oy=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(ox>2&&oy>2)hit.push([id,Math.round(ox),Math.round(oy)])}
  const g=$('brwGo').getBoundingClientRect(),bn=$('banner').getBoundingClientRect();
  const btn=[];for(const id of ['brwGo','brwFav','brwBack']){const q=$(id).getBoundingClientRect();if(q.top<bn.bottom+2)btn.push(id+' pod paskiem')}
  return {r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],W:innerWidth,H:innerHeight,hit,btn}}"""
async def one(p,w,h,ui,tag):
    b,pg,logs=await launch(p,w=w,h=h,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','uiScale':ui} if ui else {'wxMap':'false','xhint':'true'})
    await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
    if ui:
        await pg.evaluate("(u)=>{try{document.body.classList.remove('ui1','ui2');if(u)document.body.classList.add(u)}catch(e){}}",ui)
    await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T22:30').getTime()-Date.now())/1000;enterBrowse({title:'Sklep z dość długą nazwą',sub:'',label:'Sklep',lat:51.11,lon:17.03,oh:'Mo-Sa 06:00-22:00; Su 10:00-18:00'})}")
    await pg.wait_for_timeout(1200)
    r=await pg.evaluate(CHK)
    await pg.screenshot(path=f'{OUT}/{tag}.png')
    print(tag,json.dumps(r,ensure_ascii=False))
    await b.close()
async def main():
    async with async_playwright() as p:
        for (w,h,ui,tag) in ((390,844,None,'port'),(844,390,None,'land'),(360,640,None,'small'),(390,844,'ui2','port_ui2'),(844,390,'ui2','land_ui2'),(667,375,None,'land_small')):
            await one(p,w,h,ui,tag)
asyncio.run(main())
