# zrzuty stanów brzegowych: pierwsze uruchomienie, brak zgody na GPS, brak internetu, osiągnięcia, poziomo (mapa, planer, jazda)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1];OUT='/tmp/shots/st';os.makedirs(OUT,exist_ok=True)
async def shot(pg,n,ms=0):
    if ms:await pg.wait_for_timeout(ms)
    await pg.screenshot(path=f'{OUT}/{n}.png')
async def main():
    async with async_playwright() as p:
        # 1. pierwsze uruchomienie
        b,pg,logs=await launch(p,w=390,h=780,dpr=1,app=APP,ls={'intro1':None,'seenVer':None,'xhint':None,'hintSL':None})
        await shot(pg,'01_pierwsze',2500)
        await b.close()
        # 2. brak zgody na GPS
        br=await p.chromium.launch();ctx=await br.new_context(viewport={'width':390,'height':780},is_mobile=True,has_touch=True,service_workers='block',locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
        pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)))
        await pg.goto(H.ORIGIN);await pg.wait_for_timeout(4000)
        try:await pg.evaluate("()=>{const b=$('start')||document.querySelector('#gpsBtn');if(b)b.click()}")
        except Exception:pass
        await shot(pg,'02_gps_odmowa',3000)
        print('gps',L[:3])
        await br.close()
        # 3. brak internetu (wszystko poza samą stroną odrzucone)
        br=await p.chromium.launch();ctx=await br.new_context(viewport={'width':390,'height':780},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        async def off(route,req):
            if req.url.startswith(H.ORIGIN) and (req.url==H.ORIGIN or req.url.split('?')[0].endswith(('/','index.html'))):
                return await route.fulfill(status=200,content_type='text/html; charset=utf-8',body=open(APP,'rb').read())
            return await route.abort()
        await ctx.route('**/*',off)
        await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
        pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)))
        await pg.goto(H.ORIGIN);await shot(pg,'03_offline',6000)
        await pg.evaluate("()=>{showPlanner()}");await shot(pg,'04_offline_planer',800)
        print('offline',L[:3])
        await br.close()
        # 4. poziomo
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await shot(pg,'05_poziomo_mapa',500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        await shot(pg,'06_poziomo_planer',4000)
        await pg.evaluate("()=>{$('go').click()}");await pg.wait_for_timeout(3000)
        await fix(pg,51.1079,17.0385,250,12);await shot(pg,'07_poziomo_jazda',2000)
        await pg.evaluate("()=>{$('achOpen').click()}");await shot(pg,'08_poziomo_osiagniecia',800)
        print('poziomo',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
        b,pg,logs=await launch(p,w=390,h=780,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{$('achOpen').click()}");await shot(pg,'09_osiagniecia',800)
        await pg.evaluate("()=>{$('achv').querySelector('.sBody').scrollTop=600}");await shot(pg,'10_osiagniecia_dol',400)
        await b.close()
asyncio.run(main())
