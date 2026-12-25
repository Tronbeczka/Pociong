# przegląd ekranów po wersjach 540–554 (zrzuty do /tmp/shots/rv): planer z trasą i znaczkiem „Opłaty”, ustawienia „Wygląd i mapa”
# (pole „Północ u góry”), „Co nowego” rozwinięte, jazda „północ u góry” – dzień i noc, 390 i 320 px
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1]
async def osrm_route(route,request):
    _,osr=H._lazy();j=osr.osrm(request.url)
    for rt in j.get('routes',[]):
        for leg in rt.get('legs',[]):
            st=leg.get('steps',[]);big=sorted(range(len(st)),key=lambda k:-st[k]['distance'])[:2]
            for k,x in enumerate(st):x['intersections']=[{'classes':['toll']} if k in big else {}]
    await route.fulfill(status=200,content_type='application/json',body=json.dumps(j))
async def main():
    os.makedirs('/tmp/shots/rv',exist_ok=True)
    async with async_playwright() as p:
        for w,night in ((390,False),(390,True),(320,False)):
            tag=f'{w}{"n" if night else "d"}'
            b,pg,logs=await launch(p,w=w,h=780,dpr=1,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','seenVer':'540'},routes=[('https://router.project-osrm.org/route/**',osrm_route)])
            for _ in range(20):
                if await pg.evaluate("()=>$('dlg').classList.contains('open')"):break
                await pg.wait_for_timeout(400)
            try:
                await pg.click('#dlgP .nw.more');await pg.wait_for_timeout(400)
            except Exception as e:print('brak „…i więcej”',e)
            await pg.screenshot(path=f'/tmp/shots/rv/{tag}_news.png')
            await pg.evaluate("()=>{try{$('dlgOk').click()}catch(e){}}");await pg.wait_for_timeout(400)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
            for _ in range(60):
                if await pg.evaluate("()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa:')"):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'/tmp/shots/rv/{tag}_plan.png')
            await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{openSettings();setCat('look')}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/shots/rv/{tag}_look.png')
            await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(300)
            print(tag,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
