# Sytuacja ze zrzutu: zdjęcia, bez trasy, postój, 3D, mapa oddalona – czy u góry jest niebo; skale 4 → 0,02
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];ORTO=(sys.argv[3]!='0') if len(sys.argv)>3 else True;TILT=int(sys.argv[4]) if len(sys.argv)>4 else 50
OUT='/tmp/shots/zoom243';os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.0905,lon=17.0680,app=APP,ls={'ortoOn':'true' if ORTO else 'false','wxMap':'false'})
        if ORTO:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await goto(pg,51.0905,17.0680,hd=200,speed=0,zoom=1,tilt=TILT,wait=1500)
        res=[]
        for sc in (4,1,.5,.3,.2,.1,.05,.02):
            await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",sc);await pg.wait_for_timeout(2600)
            r=await pg.evaluate("()=>({s:Math.round(scaleCur*1000)/1000,hz:window.__sky().hz,edge:Math.round(window.__sky().edge),far:getComputedStyle($('vfar')).display,F:vdFar?vdFar.F||null:null})")
            res.append(r);print(json.dumps(r),flush=True)
            await pg.screenshot(path=f'{OUT}/{TAG}_{"o" if ORTO else "v"}{TILT}_{sc}.png')
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"))
        await b.close()
asyncio.run(main())
