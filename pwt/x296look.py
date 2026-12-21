import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for (w,h,tag) in ((390,844,'p'),(844,390,'l')):
          for night in (False,True):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hist':'[{"t":1766000000000,"to":"Rynek, Wrocław","km":12.4,"min":23,"est":21},{"t":1765900000000,"to":"Praca","km":8.1,"min":17,"est":18}]'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77);await pg.wait_for_timeout(3000)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}$('hist').click()}");await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}/hist_{tag}{"n" if night else "d"}.png')
            await b.close()
asyncio.run(main())
