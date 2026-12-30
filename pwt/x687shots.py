# Wersja 687: zdjęcia planera z e-winietą (ramka z przyciskiem, znaczki na kartach) na małym, średnim i poziomym ekranie, dzień i noc
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import importlib.util
spec=importlib.util.spec_from_file_location('t686','/tmp/pwt/t_v686.py');src=open('/tmp/pwt/t_v686.py').read().replace('asyncio.run(main())','')
M={};exec(compile(src,'t686','exec'),M)
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v688.html'
OUT='/tmp/shots/x687';os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for (w,h) in ((320,568),(390,844),(844,390)):
            for night in (False,True):
                b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=M['A'][0],lon=M['A'][1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
                await goto(pg,M['A'][0],M['A'][1],hd=200,speed=0,zoom=1,tilt=50,wait=300)
                if night:await pg.evaluate("()=>{night=true;applyNight()}")
                await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
                await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Szpindlerowy Młyn',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(M['B']))
                for _ in range(80):
                    if await pg.evaluate("()=>document.querySelectorAll('#altlist .alt').length===3&&!!$('vginfo').textContent"):break
                    await pg.wait_for_timeout(250)
                await pg.wait_for_timeout(500)
                nm=f'{w}x{h}'+('_noc' if night else '')
                await pg.evaluate("()=>{$('altlist').scrollIntoView({block:'start'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/karty_{nm}.png')
                await pg.evaluate("()=>{$('vginfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/notatka_{nm}.png')
                ov=await pg.evaluate("""()=>{const e=$('vginfo'),r=e.getBoundingClientRect(),b=e.querySelector('.vgAv'),rb=b&&b.getBoundingClientRect(),g=$('go').getBoundingClientRect();
                  return {w:Math.round(r.width),h:Math.round(r.height),btn:rb?[Math.round(rb.width),Math.round(rb.height)]:null,sw:document.documentElement.scrollWidth>innerWidth,
                    over:[...e.querySelectorAll('*')].some(x=>{const q=x.getBoundingClientRect();return q.right>r.right+1||q.left<r.left-1})}}""")
                print(nm,ov,[l for l in logs if 'pageerror' in l][:2])
                await b.close()
asyncio.run(main())
