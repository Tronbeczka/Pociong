# zrzuty do obejrzenia (wersje 310–318): dymek odpowiedzi głosowej (długi tekst), podpowiedź „Parking przy celu”, panel zgłoszeń po „zgłoś”,
# „Polecenia głosowe” (pomoc), „Trasa zakończona” po „zakończ trasę”; dzień / noc; 360×740
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
FAKE="window.webkitSpeechRecognition=window.SpeechRecognition=class{constructor(){window.__rec=this}start(){}stop(){if(this.onend)this.onend()}};"
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=360,h=740,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await pg.context.add_init_script(FAKE)
        await pg.reload(wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(600)
        await pg.evaluate("(n)=>{try{if(night!==n){night=n;applyNight()}}catch(e){}}",NIGHT)
        await fix(pg,51.1079,17.0385,30,0)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1500)
        # długa odpowiedź w dymku przy mikrofonie
        await pg.evaluate("()=>{$('mic').click();window.__rec.onresult({results:[[{transcript:'o której dojadę'}]]});window.__rec.onend()}")
        await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/eta.png')
        await pg.evaluate("()=>{$('mic').click();window.__rec.onresult({results:[[{transcript:'zrób mi kawę z mlekiem'}]]});window.__rec.onend()}")
        await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/nierozumiem.png')
        await pg.evaluate("()=>{poi=[{id:9,kind:'parking',lat:endPt.lat+100/111195,lon:endPt.lon,name:'Parking Rynek',fee:'yes'}];window.voiceCmd('gdzie zaparkować')}")
        await pg.wait_for_timeout(700);await pg.screenshot(path=f'{OUT}/parking.png')
        await pg.evaluate("()=>{$('evToast').style.display='none';window.voiceCmd('zgłoś')}")
        await pg.wait_for_timeout(700);await pg.screenshot(path=f'{OUT}/zglos.png')
        await pg.evaluate("()=>{$('repCancel').click();window.voiceCmd('pomoc')}")
        await pg.wait_for_timeout(700);await pg.screenshot(path=f'{OUT}/pomoc.png')
        await pg.evaluate("()=>{if($('dlg').classList.contains('open'))$('dlgOk').click();window.voiceCmd('zakończ trasę')}")
        await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{OUT}/koniec.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
