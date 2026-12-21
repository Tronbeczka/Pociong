import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{dlg({ic:'warn',title:'Usunąć ten przejazd?',text:'Przejazd zniknie z mapy na tym telefonie.',ok:'Usuń',no:'Anuluj'})}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/krotkie.png',clip={'x':0,'y':250,'width':390,'height':360})
        await b.close()
asyncio.run(main())
