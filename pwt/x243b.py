# Wersja 243: czy u góry ekranu nigdy nie ma nieba – różne ekrany, nachylenia, skale; także W TRAKCIE oddalania i jazdy (każda klatka)
# argumenty: APP TAG W H orto(1/0) tilt
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);ORTO=sys.argv[5]!='0';TILT=int(sys.argv[6])
OUT='/tmp/shots/x243b';os.makedirs(OUT,exist_ok=True)
REC="""()=>{window.__hz=[];const f=()=>{try{const s=window.__sky();window.__hz.push([Math.round(performance.now()),s.hz,Math.round(scaleCur*1000)/1000])}catch(e){};window.__rq=requestAnimationFrame(f)};window.__rq=requestAnimationFrame(f)}"""
STOP="""()=>{cancelAnimationFrame(window.__rq);const a=window.__hz;let bad=a.filter(x=>x[1]>=0);return {n:a.length,bad:bad.length,max:Math.max(-1,...a.map(x=>x[1])),first:bad.slice(0,4)}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,lat=51.0905,lon=17.0680,app=APP,ls={'ortoOn':'true' if ORTO else 'false','wxMap':'false'})
        if ORTO:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await goto(pg,51.0905,17.0680,hd=200,speed=0,zoom=1,tilt=TILT,wait=1500)
        info=await pg.evaluate("()=>({P:PERSP,css:getComputedStyle($('view')).perspective,S:$('rot').clientWidth,tilt:tiltE()})");print('info',json.dumps(info))
        res=[]
        for sc in (4,1,.3,.1,.02):
            await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",sc);await pg.wait_for_timeout(2600)
            r=await pg.evaluate("()=>({s:Math.round(scaleCur*1000)/1000,hz:window.__sky().hz,farEh:Math.round(farEh),F:vdFar?vdFar.F:null,far:getComputedStyle($('vfar')).display})")
            res.append(r);print(json.dumps(r),flush=True)
            await pg.screenshot(path=f'{OUT}/{TAG}_{W}x{H}_{"o" if ORTO else "v"}{TILT}_{sc}.png')
        # oddalanie przyciskiem „−” (×1/1,45) kilka razy z rzędu, zapis każdej klatki
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",3);await pg.wait_for_timeout(2500)
        await pg.evaluate(REC)
        for i in range(5):
            await pg.evaluate("()=>{setZoom(zoomMul/1.45)}");await pg.wait_for_timeout(450)
        await pg.wait_for_timeout(1500)
        r=await pg.evaluate(STOP);print('oddalanie przyciskiem',json.dumps(r),flush=True)
        # płynne oddalanie (jak szczypanie): co 40 ms o 4%, 2 s
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",3);await pg.wait_for_timeout(2500)
        await pg.evaluate(REC)
        for i in range(50):
            await pg.evaluate("()=>{setZoom(zoomMul*.96)}");await pg.wait_for_timeout(40)
        await pg.wait_for_timeout(1200)
        r=await pg.evaluate(STOP);print('oddalanie płynne',json.dumps(r),flush=True)
        # obrót mapy (zmiana kierunku jazdy o 90°) przy oddaleniu
        await pg.evaluate("(sc)=>{setZoom(sc/scaleBase)}",.5);await pg.wait_for_timeout(2000)
        await pg.evaluate(REC)
        await fix(pg,51.0905,17.0680,hd=290,speed=0);await pg.wait_for_timeout(2500)
        r=await pg.evaluate(STOP);print('obrót',json.dumps(r),flush=True)
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])"),'logs',logs[:3])
        await b.close()
asyncio.run(main())
