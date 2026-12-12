# Dalsza mapa w mieście: Legnicka (trasa), 50 km/h, widok kierowcy – zdjęcia (generator t_v221) i rysowana, dzień i noc; czas malowania dalszej mapy
# python3 x242city.py APP TAG [tryby]
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
APP=sys.argv[1];TAG=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
OUT='/tmp/shots/city242p';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        for nm,orto,night in (('zdj_d',True,False),('rys_d',False,False),('zdj_n',True,True),('rys_n',False,True)):
            if ONLY and nm not in ONLY:continue
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,night=night,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:
                G.M['hr']='full'
                await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
            await pg.evaluate("""()=>{if(typeof paintFar==='function'){const o=paintFar;window.__pf=[];window.paintFar=function(){const t=performance.now();const r=o.apply(this,arguments);__pf.push(Math.round(performance.now()-t));return r}}}""")
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=1,tilt=64,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter()}")
            dd=1200
            for i in range(16):
                la,lo,h=at(dd);await fix(pg,la,lo,h,14);await pg.wait_for_timeout(450);dd+=14*0.45*2
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
            await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f'{OUT}/{TAG}_{nm}.png')
            r=await pg.evaluate("()=>({sky:window.__sky?window.__sky():null,pf:window.__pf||null,far:typeof vdFar!=='undefined'&&vdFar?{z:vdFar.z,keys:vdFar.keys?vdFar.keys.length:null,miss:vdFar.miss?vdFar.miss.length:null,s:Math.round(vdFar.s*1000)/1000}:null,orto:ORTO.size,tilt:tiltE(),sc:scaleCur})")
            print(nm,json.dumps(r),flush=True)
            el=await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])")
            if el:print('  errLog',el[:4])
            await b.close()
asyncio.run(main())
