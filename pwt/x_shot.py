# zrzut dowolnego stanu: python3 x_shot.py APP OUT.png "js1" ["js2" ...]  (każdy js wykonywany po kolei, 600 ms przerwy); opcje: W=, H=, DPR=, NIGHT=1
import asyncio,sys,json,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];JS=sys.argv[3:]
W=int(os.environ.get('W','390'));H=int(os.environ.get('H','844'));DPR=float(os.environ.get('DPR','2'));NIGHT=os.environ.get('NIGHT')=='1'
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=DPR,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true','hint104':'1','hintSL':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=800)
        for j in JS:
            try:await pg.evaluate(j)
            except Exception as e:print('!',j[:60],str(e)[:150])
            await pg.wait_for_timeout(int(os.environ.get('WAIT','600')))
        await pg.screenshot(path=OUT);print('ok',OUT,[l for l in logs if 'pageerror' in l][:2])
        await b.close()
asyncio.run(main())
