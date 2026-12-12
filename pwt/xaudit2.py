# Przegląd paneli: planowanie trasy (puste i z celem), wyszukiwanie (z podpowiedziami – odpowiedź Photon podstawiona), ustawienia, okno dialogowe,
# osiągnięcia, historia – dzień/noc. python3 xaudit2.py APP TAG [noc 0/1] [W H]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
W=int(sys.argv[4]) if len(sys.argv)>4 else 390;H=int(sys.argv[5]) if len(sys.argv)>5 else 844
OUT=os.environ.get('OUT','/tmp/shots/audit2');os.makedirs(OUT,exist_ok=True)
N=('n' if NIGHT else 'd')+('L' if W>H else '')
PH={"features":[
 {"geometry":{"coordinates":[17.0320,51.1100]},"properties":{"name":"Rynek","city":"Wrocław","type":"street","osm_key":"highway","postcode":"50-101"}},
 {"geometry":{"coordinates":[17.0330,51.1095]},"properties":{"name":"Rynek Ratusz","city":"Wrocław","type":"house","osm_key":"amenity","osm_value":"townhall"}},
 {"geometry":{"coordinates":[17.0400,51.1050]},"properties":{"name":"Rynek Kleparski","city":"Kraków","type":"street","osm_key":"highway"}},
 {"geometry":{"coordinates":[16.9000,51.2000]},"properties":{"name":"Rynek","city":"Oborniki Śląskie","type":"street","osm_key":"highway"}}]}
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps(PH))
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,routes=[('https://photon.komoot.io/**',photon)])
        async def shot(nm,w=450):
            await pg.wait_for_timeout(w);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1500)
        await pg.evaluate("()=>{try{showPlanner()}catch(e){$('pick').style.display='flex'}}");await shot('01_planner',700)
        await pg.evaluate("()=>{F.to.pt={lat:51.0905,lon:17.0680,label:'Galeria Dominikańska'};F.to.el.value='Galeria Dominikańska';try{F.to.el.dispatchEvent(new Event('change'))}catch(e){};try{planPreview&&planPreview()}catch(e){}}")
        await shot('02_planner_dest',2500)
        await pg.evaluate("()=>{$('pick').scrollTop=9999;const bx=document.querySelector('#pick .box');if(bx)bx.scrollTop=9999}");await shot('03_planner_scrolled',500)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
        await pg.keyboard.type('Rynek');await shot('04_search',2000)
        await pg.evaluate("()=>{try{$('srchX').click()}catch(e){};try{$('srchBox').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{openSettings()}");await shot('05_settings',500)
        await pg.evaluate("()=>{setCat('look')}");await shot('06_set_look',400)
        await pg.evaluate("()=>{const b=document.querySelector('#settings .sBody');b.scrollTop=b.scrollHeight*.45}");await shot('07_set_look2',400)
        await pg.evaluate("()=>{setCat('snd')}");await shot('08_set_snd',400)
        await pg.evaluate("()=>{setCat('')}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{$('achOpen').click()}");await shot('09_ach',600)
        await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
        await pg.evaluate("""()=>{LSput('hist',[{t:Date.now()-86400000,from:'Rynek, Wrocław',to:'Legnicka 12, Wrocław',km:6.2,min:17,x:3},{t:Date.now()-3600000,from:'Dom',to:'Praca',km:12.4,min:24,x:5}]);$('hist').click()}""");await shot('10_hist')
        await pg.evaluate("()=>{try{$('histbox').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{try{dlg({ic:'warn',title:'Usunąć zapisane miejsce?',text:'Miejsce „Praca” zniknie z listy ulubionych.',ok:'Usuń',no:'Anuluj'})}catch(e){console.log(e)}}");await shot('11_dialog')
        print(TAG,N,'errLog',await pg.evaluate("()=>(window.errLog||[]).map(e=>[e.s,e.m]).slice(-5)"),'logs',[l for l in logs][:3])
        await b.close()
asyncio.run(main())
