# Wersja 507: tablica przejazdu otwarta z listy w planerze – godziny na liście od razu odświeżone (ta sama minuta co „Będziesz tu ok. …”)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v507.html');VER=os.environ.get('VER','wersja 507')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  gtfs=[];xDepartures=c=>[]}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2")
        await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        r0=await pg.evaluate("()=>$('rxList').querySelectorAll('.rxr')[1].querySelector('.xt').textContent")
        await pg.evaluate("()=>{window.__dn0=Date.now.bind(Date);Date.now=()=>window.__dn0()+150000}")   # jakby minęło 2,5 min bez odświeżenia listy
        await pg.click('#rxList .rxr >> nth=1');await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>{const l=$('xBoard').querySelector('.xme'),m=l&&l.textContent.match(/Będziesz tu ok\\. (\\d\\d:\\d\\d)/);return {b:m&&m[1],row:$('rxList').querySelectorAll('.rxr')[1].querySelector('.xt').textContent}}")
        await pg.evaluate("()=>{Date.now=window.__dn0}")
        t('po otwarciu tablicy z listy – godzina na liście odświeżona i taka sama jak na tablicy',ok and bool(r['b']) and r['row']==r['b'] and r['row']!=r0,(ok,r0,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
