# koszt malowania: szczegółowa mapa (paintVec) i dalsza (paintFar) – z wymuszonym wykonaniem rysowania (odczyt piksela)
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1]
A=(51.1079,17.0385);B=(51.1175,16.9900)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        for nm,orto in (('rys',False),('zdj',True)):
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=1,tilt=64,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter()}")
            dd=1200
            for i in range(10):
                la,lo,h=at(dd);await fix(pg,la,lo,h,14);await pg.wait_for_timeout(450);dd+=14*0.45*2
            await pg.wait_for_timeout(3000)
            r=await pg.evaluate("""()=>{const S=$('rot').clientWidth,o={near:[],far:[]};
              for(let i=0;i<4;i++){let t=performance.now();paintVec(vd.cam,null,0);vctx.getImageData(0,0,1,1);o.near.push(Math.round(performance.now()-t));
                if(typeof paintFar==='function'&&vdFar){t=performance.now();paintFar(vdFar.cam,S);farCtx.getImageData(0,0,1,1);o.far.push(Math.round(performance.now()-t))}}
              o.vq=vq;o.farQ=typeof farQ!=='undefined'?farQ:null;o.S=S;return o}""")
            print(nm,json.dumps(r),flush=True)
            await b.close()
asyncio.run(main())
