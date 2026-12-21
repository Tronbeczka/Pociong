# zrzut: podpowiedzi „Szpital w pobliżu” i „Apteka w pobliżu” (nowe ikony); dzień / noc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("""()=>{fetchOverpass=async q=>{const la=last.lat,lo=last.lon;return {elements:/hospital/.test(q)?[{type:'node',id:1,lat:la+0.02,lon:lo,tags:{name:'Szpital Wojewódzki'}}]:/pharmacy/.test(q)?[{type:'node',id:3,lat:la+300/111195,lon:lo,tags:{name:'Apteka Pod Lwem'}}]:[]}}}""")
        await pg.evaluate("()=>window.voiceCmd('najbliższy szpital')");await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{OUT}/szpital.png',clip={'x':0,'y':0,'width':390,'height':300})
        await pg.evaluate("()=>{$('evToast').style.display='none';window.voiceCmd('gdzie jest apteka')}");await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{OUT}/apteka.png',clip={'x':0,'y':0,'width':390,'height':300})
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
