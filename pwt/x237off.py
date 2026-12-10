# Bez internetu: plan trasy, wyszukiwarka, tablica przejazdu, ustawienia – skan tekstów (surowe komunikaty przeglądarki, undefined, NaN)
# python3 x237off.py APP
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
A=(51.1079,17.0385);B=(51.1175,16.9900)
BAD=re.compile(r"\bundefined\b|\bNaN\b|\bnull\b|Failed to fetch|Load failed|NetworkError|TypeError|\[object|Infinity|ERR_|net::")
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP)
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=50,wait=1500)
        found={}
        async def scan(nm):
            await pg.wait_for_timeout(500)
            txt=await pg.evaluate("()=>document.body.innerText")
            for ln in txt.split('\n'):
                for m in BAD.finditer(ln):
                    k=(m.group(0),ln.strip()[:160])
                    if k not in found:found[k]=nm
        await pg.context.set_offline(True)
        await pg.wait_for_timeout(1500);await scan('offline start')
        await pg.screenshot(path='/tmp/shots/off237_a.png')
        # plan trasy bez internetu
        await pg.evaluate("()=>{try{showPlanner()}catch(e){}}")
        await pg.evaluate("""(b)=>{F.to.pt={lat:b[0],lon:b[1]};F.to.el.value='Legnicka';try{planRoute()}catch(e){}}""",list(B))
        await pg.wait_for_timeout(6000);await scan('plan offline')
        await pg.screenshot(path='/tmp/shots/off237_b.png')
        await pg.evaluate("()=>{try{hidePlanner()}catch(e){}}")
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.fill('#srchIn','Legnicka');await pg.wait_for_timeout(3000);await scan('wyszukiwarka offline')
        await pg.screenshot(path='/tmp/shots/off237_c.png')
        await pg.evaluate("()=>{try{$('srchX').click()}catch(e){}$('srchBox').style.display='none'}")
        await pg.evaluate("()=>{let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(b)showBoard(b)}");await scan('tablica offline')
        await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        for c in ['','data','about']:
            await pg.evaluate("(c)=>{openSettings();setCat(c)}",c);await scan('ustawienia '+c)
        await pg.evaluate("()=>{setCat('data');$('dlarea').click()}");await pg.wait_for_timeout(4000);await scan('pobierz mapę offline')
        await pg.evaluate("()=>closeSettings()")
        await pg.wait_for_timeout(20000);await scan('offline po 20 s')
        await pg.screenshot(path='/tmp/shots/off237_d.png')
        for k,v in found.items():print(repr(k[0]),'|',v,'|',k[1])
        print('znalezionych:',len(found))
        await b.close()
asyncio.run(main())
