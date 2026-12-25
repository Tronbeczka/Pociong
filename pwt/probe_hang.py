# serwery, które przyjmują połączenie, ale nigdy nie odpowiadają (zerwany zasięg w połowie, „czarna dziura”) – co wtedy wisi bez końca?
# Użycie: python3 probe_hang.py APP WZORZEC [sekundy] – WZORZEC: wyrażenie regularne adresu, który ma „wisieć” (np. 'raw\.githubusercontent', 'overpass')
import asyncio,sys,os,json,time,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1];FR=sys.argv[2];SEC=int(sys.argv[3]) if len(sys.argv)>3 else 45
HUNG=[]
async def hang(route,req):
    HUNG.append(req.url[:100]);await asyncio.sleep(3600)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[(re.compile(FR),hang)])
        t0=time.time()
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        while time.time()-t0<SEC:await pg.wait_for_timeout(2000)
        r=await pg.evaluate("()=>({vec:!!vecData,vecErr,route:!!route,rinfo:$('rinfo').textContent.slice(0,140),tt:($('ttstat')||{}).textContent,ttBusy,info:$('info').textContent.slice(0,160),xs:route&&route.xs?route.xs.length:null})")
        print(FR,'po',SEC,'s:',json.dumps(r,ensure_ascii=False));print('  wiszące zapytania:',len(HUNG),HUNG[:3])
        print('  błędy:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
