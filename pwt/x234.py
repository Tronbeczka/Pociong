# Wersja 234: zrzuty ikon na mapie (przejazdy z etykietą, sygnalizatory, pociągi, fotoradary) na sztucznym zdjęciu lotniczym i na rysowanej mapie
# python3 x234.py APP TAG  → /tmp/shots/x234_TAG_{orto2d,orto3d,night2d,vec2d}.png
import asyncio,sys,os,math,io,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
APP=sys.argv[1] if len(sys.argv)>1 else '';TAG=sys.argv[2] if len(sys.argv)>2 else '';ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
XL,XO=51.1378168,17.0679643   # przejazd na ul. Czajkowskiego (Wrocław), droga ok. 320°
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
SCENE="""(a)=>{const [XL,XO,C1,C2]=a;   // pociągi (jeden „najbliższy” z nazwą) i fotoradary: przed przejazdem i za nim
  trains.length=0;trains.push({id:'IC 3504 Wrocław Gł. → Poznań',lat:XL+.00045,lon:XO+.0009,rt:true,heading:50},{id:'KD 66512 Jelenia Góra → Wrocław',lat:XL-.0006,lon:XO-.0011,rt:false,heading:230});
  nearTrainId='IC 3504 Wrocław Gł. → Poznań';
  cams.length=0;cams.push({id:9001,lat:C1[0],lon:C1[1],avg:false},{id:9002,lat:C2[0],lon:C2[1],avg:true,role:'from'});
  const cb=$('camShow');if(cb)cb.checked=true;
}"""
HIDE="()=>{for(const id of ['evToast','jp'])try{$(id).style.display='none'}catch(e){}}"
async def main():
    async with async_playwright() as p:
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary'])
        hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360   # w stronę przejazdu
        C1=list(roadpos(*at(-90),['tertiary'])[:2]);C2=list(roadpos(*at(260),['tertiary'])[:2]);DST=at(700)
        print('auto',la,lo,hd,tg.get('highway'),tg.get('name'))
        for mode in ('orto2d','orto3d','night2d','vec2d'):
            if ONLY and mode not in ONLY:continue
            orto=mode!='vec2d';night=mode=='night2d'
            b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'},night=night)
            await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
            await pg.evaluate("(n)=>{HR.mode=-1;if(night!==n){night=n;applyNight()}}",night)
            await goto(pg,la,lo,hd=hd,speed=0,zoom=1.6,tilt=0,wait=1200)
            await plan(pg,DST[0],DST[1]);await pg.wait_for_timeout(4500)
            for k_ in range(3):await fix(pg,la,lo,hd,8);await pg.wait_for_timeout(500)
            await pg.evaluate(SCENE,[XL,XO,C1,C2])
            await cam(pg,1.6 if mode!='orto3d' else 1.3,50 if mode=='orto3d' else 0);await pg.wait_for_timeout(3500)
            await pg.evaluate(HIDE);await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/shots/x234_{TAG}_{mode}.png')
            st=await pg.evaluate("()=>({sg:SGP.last,xs:xAll.size,tr:trains.length,cams:cams.length,o:document.body.classList.contains('orto'),show:ortoShow})")
            print(TAG,mode,st,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
if __name__=='__main__':asyncio.run(main())
