# Mgła / niebo w widoku 3D: jazda A8 przy 78 km/h z trasą (widok kierowcy), zdjęcia i rysowana mapa, 3D i 3D+ – zrzuty, położenie brzegu mapy i wysokość nieba
# python3 x242fog.py APP TAG [tryby]
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
OUT='/tmp/shots/fog242';os.makedirs(OUT,exist_ok=True)
SKYINFO="""()=>{const e=$('sky'),cs=getComputedStyle(e),r=e.getBoundingClientRect(),tb=$('top').getBoundingClientRect().bottom;
  const f=$('vfar');return {sky:window.__sky?window.__sky():null,skyH:Math.round(r.height),skyOp:cs.opacity,skyDisp:cs.display,tilt:Math.round(tiltE()*10)/10,scale:Math.round(scaleCur*100)/100,top:Math.round(tb),
   far:f?{disp:getComputedStyle(f).display,op:getComputedStyle(f).opacity,tr:f.style.transform}:null,H:innerHeight}}"""
async def main():
    import osrm
    a,o,hd,_=roadpos(51.1637,16.9720,('motorway',))
    k=111195*math.cos(math.radians(a))
    d=6000;ta,to=a+d*math.cos(math.radians(hd))/111195,o+d*math.sin(math.radians(hd))/k
    b2,b3,_,_=roadpos(ta,to,('motorway',))
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{o},{a};{b3},{b2}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    res={}
    async with async_playwright() as p:
        for nm,orto,tdeg in (('zdj3d',True,50),('zdj3dplus',True,64),('rys3d',False,50),('rys3dplus',False,64)):
            if ONLY and nm not in ONLY:continue
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=1,tilt=tdeg,wait=1500)
            await plan(pg,co[-1][0],co[-1][1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}setZoom(1);updRecenter()}")
            dd=50
            for i in range(14):
                la,lo,h=at(dd);await fix(pg,la,lo,h,21.7);await pg.wait_for_timeout(420);dd+=21.7*0.42*2.4
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
            await pg.wait_for_timeout(1500)
            r=await pg.evaluate(SKYINFO)
            await pg.screenshot(path=f'{OUT}/{TAG}_{nm}.png')
            res[nm]=r
            print(nm,json.dumps(r),flush=True)
            el=await pg.evaluate("()=>errLog.map(e=>[e.s,e.m])")
            if el:print('  errLog',el[:4])
            await b.close()
asyncio.run(main())
