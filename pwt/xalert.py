# Ostrzeżenia w działaniu (jak dawny tryb demo): przejazd ~830 m przed autem, pociąg nadjeżdża ze wschodu 100 km/h. Zrzuty: daleko, średnio, blisko
# (baner, karta pociągu), alarm, znak/fotoradar przed autem. python3 xalert.py APP TAG [noc 0/1] [W H]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
W=int(sys.argv[4]) if len(sys.argv)>4 else 390;H=int(sys.argv[5]) if len(sys.argv)>5 else 844
OUT='/tmp/shots/alert';os.makedirs(OUT,exist_ok=True);N=('n' if NIGHT else 'd')+('L' if W>H else '')
SETUP="""()=>{stopDemo();demo=true;if(watchId!=null){navigator.geolocation.clearWatch(watchId);watchId=null}
 const c0={lat:51.1079,lon:17.0385},X={id:1,lat:c0.lat+0.0075,lon:c0.lon};crossings=[X];xAll.clear();xAll.set(X.id,X);xLayer.clearLayers();
 window.__car={lat:c0.lat,lon:c0.lon};window.__tr={id:'DEMO',lat:X.lat,lon:X.lon+0.045,speed:100,heading:270};trains=[window.__tr];spoken={};$('alarmOn').checked=true;return X}"""
STEP="""(n)=>{for(let i=0;i<n;i++){__car.lat+=11/111000;__tr.lon-=(100/3.6)/(111000*Math.cos(rad(51.1154)));}
 evaluate({lat:__car.lat,lon:__car.lon,speed:11,heading:0,coords:{latitude:__car.lat,longitude:__car.lon,speed:11,heading:0,accuracy:5}});
 return {d:Math.round(dist(__car.lat,__car.lon,51.1154,17.0385)),tr:Math.round(dist(__tr.lat,__tr.lon,51.1154,17.0385)),lv:bannerLv,big:$('big').textContent,sub:$('sub').textContent,dist:$('dist').textContent,tc:getComputedStyle($('tcard')).display,al:$('alarm').style.display}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=11,zoom=1,tilt=50,wait=1500)
        await pg.evaluate(SETUP)
        shots={'far':(5,1400),'mid':(30,1100),'near':(52,900)}
        k=0
        for nm,(n,w) in shots.items():
            r=await pg.evaluate(STEP,n-k);k=n
            await pg.wait_for_timeout(w);print(nm,json.dumps(r,ensure_ascii=False))
            await pg.evaluate("()=>{if($('alarm').style.display==='flex'){$('alarm').dataset.was='1';$('alarm').style.display='none'}}")
            await pg.screenshot(path=f'{OUT}/{TAG}_{N}_{nm}.png')
            await pg.evaluate("()=>{if($('alarm').dataset.was){$('alarm').style.display='flex';delete $('alarm').dataset.was}}")
        await pg.evaluate("()=>{showAlarm(35,320,'x2')}");await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_alarm.png')
        await pg.evaluate("()=>{$('alarm').style.display='none';stopDemo();const el=$('sig');$('sigi').innerHTML=SIG_ICON.camera||'';$('sigt').textContent='Za 150 m fotoradar · limit 50';el.classList.add('on')}")
        await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_sig.png')
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m]).slice(-4)"),logs[:3])
        await b.close()
asyncio.run(main())
