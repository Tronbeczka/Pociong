# Autostrada A8 przy 120 km/h: wygląd mapy przy dużej prędkości (oddalenie zależne od prędkości, napisy, niebo, znaki) – rysowana/zdjęcia, dzień/noc
# python3 x239hw.py APP TAG
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/hw239';os.makedirs(OUT,exist_ok=True)
async def main():
    import osrm
    a,o,hd,_=roadpos(51.1637,16.9720,('motorway',))
    k=111195*math.cos(math.radians(a))
    # cel ok. 6 km dalej w kierunku jazdy, przyciągnięty do A8
    d=6000;ta,to=a+d*math.cos(math.radians(hd))/111195,o+d*math.sin(math.radians(hd))/k
    b2,b3,_,_=roadpos(ta,to,('motorway',))
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{o},{a};{b3},{b2}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co);print('trasa',round(cum[-1]),'m')
    async with async_playwright() as p:
        for nm,orto,night,tilt in (('vd3',False,False,50),('vn3',False,True,50),('od3',True,False,50),('vd2',False,False,0)):
            b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],night=night,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            la,lo,h=at(0)
            await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=tilt,wait=1500)
            await plan(pg,co[-1][0],co[-1][1]);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            dd=50
            for i in range(24):
                la,lo,h=at(dd);await fix(pg,la,lo,h,33.3);await pg.wait_for_timeout(330);dd+=33.3*0.33*3
            await pg.evaluate("()=>{for(const id of ['evToast'])try{$(id).style.display='none'}catch(e){}}")
            await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{OUT}/{TAG}_{nm}.png')
            s=await pg.evaluate("()=>({zoom:typeof scaleCur!=='undefined'?scaleCur:null,lim:$('lim').style.display!=='none'?$('limv').textContent:null,spd:$('spd')?$('spd').textContent:null})")
            print(nm,s,'errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w])"),[l for l in logs if 'rror' in l][:3],flush=True)
            await b.close()
asyncio.run(main())
