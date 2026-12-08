import asyncio,sys,os,math,io,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
APP=os.environ.get('APP','/tmp/app/v225.html')
async def geo(route,req):
    u=req.url
    if 'HighResolution' in u:return await route.fulfill(status=404,body='')
    m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
    if not m:return await route.fulfill(status=400,body='')
    z,y,x=map(int,m.groups())
    if z>=16:body=aer.tile(z,x,y)
    else:
        b=io.BytesIO();aer._noise().save(b,'JPEG',quality=80);body=b.getvalue()
    return await route.fulfill(status=200,content_type='image/jpeg',headers={'Cache-Control':'no-store'},body=body)
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true','wxMap':'false'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.evaluate("()=>{HR.mode=-1}")
        await goto(pg,la,lo,hd=hd,speed=0,zoom=2.4,tilt=0,wait=1000)
        for k_ in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(400)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(5000)
        ST="()=>{const e=$('carIcon'),t=$('carTopW'),r=$('carTop').getBoundingClientRect();return {s:+scaleCur.toFixed(2),tilt:tiltDeg,show:ortoShow,top:t.style.display!=='none',vis:e.style.visibility,w:e.style.width,tr:$('carTop').style.transform,bb:[Math.round(r.width),Math.round(r.height)],route:!!route}}"
        async def shot(tag):
            await pg.wait_for_timeout(2500);await pg.screenshot(path=f'/tmp/shots/x225_{tag}.png');print(tag,await pg.evaluate(ST))
        await shot('2d_24')
        await pg.evaluate("()=>{setZoom(20/scaleBase)}");await shot('2d_20')
        await pg.evaluate("()=>{setZoom(40/scaleBase)}");await shot('2d_40')
        await cam(pg,1.0,50);await shot('3d_10')
        await pg.evaluate("()=>{setZoom(15/scaleBase)}");await shot('3d_15')
        await pg.evaluate("()=>{enterFree();tgtRot+=100;rotOff+=100}");await shot('3d_free_rot')
        await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1500)
        await cam(pg,1.0,0);await shot('vec_2d')
        await cam(pg,1.0,50);await pg.evaluate("()=>{enterFree();tgtRot+=100;rotOff+=100}");await shot('vec_3d_rot')
        print([l for l in logs if 'pageerror' in l][:5])
        await b.close()
if __name__=="__main__":asyncio.run(main())
