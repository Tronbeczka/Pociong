# zdjęcia ekranów do przeglądu wzrokiem: podgląd miejsca z godzinami, okno tygodnia, „W pobliżu” z przełącznikiem, planer z napisem o celu;
# rozmiary: telefon mały / zwykły / duży, poziomo; interfejs zwykły i największy; dzień i noc. Użycie: python3 x657shots.py APP OUTDIR
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'}}]}))
    await route.fallback()
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
async def main():
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        for w,h,ui,night in ((360,740,'0',0),(390,844,'0',0),(390,844,'0',1),(412,915,'2',0),(320,568,'0',0),(844,390,'0',0),(844,390,'2',1)):
            tag=f'{w}x{h}_ui{ui}_{"noc" if night else "dzien"}'
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=A[0],lon=A[1],app=APP,night=bool(night),ls={'wxMap':'false','xhint':'true','uiSize':ui},routes=[('**/api/interpreter',ovp)])
            await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=700)
            await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",'2026-12-28T21:00')
            await pg.evaluate("()=>{enterBrowse({title:'Apteka Pod Złotym Lwem',sub:'',label:'Apteka Pod Złotym Lwem, Wrocław',lat:51.11,lon:17.03,oh:'Mo-Fr 08:00-12:00,13:00-20:00; Sa 09:00-14:00; Su off'})}");await pg.wait_for_timeout(1400)
            await pg.screenshot(path=f'{OUT}/{tag}_1podglad.png')
            await pg.click('#brwOh');await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}/{tag}_2tydzien.png')
            await pg.click('#dlgOk');await pg.wait_for_timeout(200)
            await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(500)
            await pg.evaluate(NB,[['pharm','Apteka Centralna',300,'Mo-Fr 08:00-20:00'],['pharm','Apteka Pod Orłem',900],['pharm','Apteka Całodobowa',1500,'24/7'],['fuel','Orlen',500,'24/7']])
            await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='pharm');b&&b.click()}");await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{OUT}/{tag}_3wpoblizu.png')
            await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{OUT}/{tag}_4ukryte.png')
            await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(200)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':'Apteka Testowa','sub':'Wrocław','label':'Apteka Testowa, Wrocław','lat':B[0],'lon':B[1],'osm':'N4242'})
            for _ in range(40):
                if await pg.evaluate("()=>!!($('ohinfo')&&$('ohinfo').textContent)"):break
                await pg.wait_for_timeout(250)
            await pg.evaluate("()=>{$('ohinfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/{tag}_5planer.png')
            await pg.click('#ohinfo');await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}/{tag}_6tydzien_planer.png')
            err=[l for l in logs if 'pageerror' in l];print(tag,'błędy:',err[:2],flush=True)
            await b.close()
asyncio.run(main())
