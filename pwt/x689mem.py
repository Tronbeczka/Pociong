# pamięć przy długiej jeździe: ta sama trasa (ok. 26 km) trzy razy z rzędu, z otwieraniem list i wyszukiwarki po drodze; po każdym okrążeniu
# odśmiecanie (CDP) i pomiar sterty JS oraz liczby węzłów DOM – sterta i DOM nie powinny rosnąć z okrążenia na okrążenie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v688.html'
LAPS=int(sys.argv[2]) if len(sys.argv)>2 else 3
src=open('/tmp/pwt/x266soak.py').read();i=src.index('async def main');M={};exec(compile(src[:i],'x266','exec'),M)
DST=M['DST'];PTS=M['PTS'];FEED=M['FEED'];ACTS=M['ACTS']
async def heap(pg,cdp):
    for _ in range(3):
        await cdp.send('HeapProfiler.collectGarbage');await pg.wait_for_timeout(300)
    h=await cdp.send('Runtime.getHeapUsage')
    n=await pg.evaluate("()=>({dom:document.getElementsByTagName('*').length,ohf:(typeof OHF!=='undefined'&&OHF.size)||0,ohx:(typeof OHX!=='undefined'&&OHX.size)||0})")
    return round(h['usedSize']/1048576,2),n
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        cdp=await pg.context.new_cdp_session(pg)
        R=[]
        for lap in range(LAPS):
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
            await plan(pg,*DST)
            for _ in range(60):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
                await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            L=await pg.evaluate("()=>route?route.len:0")
            h0=await heap(pg,cdp)
            a=20;k=0
            while a<L-30 and await pg.evaluate("()=>!!route"):
                v=14 if a<6000 or a>L-5000 else 30
                pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*9),'step':v})
                await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*10
                await pg.wait_for_timeout(200)
                if k%5==0:
                    nm,op,cl=ACTS[(k//5)%len(ACTS)]
                    try:
                        await pg.evaluate(op);await pg.wait_for_timeout(250);await pg.evaluate(cl)
                    except Exception as e:pass
                k+=1
            await pg.evaluate("()=>{try{if(route)endRoute&&endRoute()}catch(e){}try{clearRoute()}catch(e){}}");await pg.wait_for_timeout(800)
            h1=await heap(pg,cdp)
            print(f'okrążenie {lap+1}: trasa {round(L)} m, sterta po starcie {h0[0]} MB, po jeździe {h1[0]} MB, DOM {h0[1]["dom"]}→{h1[1]["dom"]}, OHF {h1[1]["ohf"]}, OHX {h1[1]["ohx"]}',flush=True)
            R.append((h0,h1))
        err=[l for l in logs if 'pageerror' in l]
        g=R[-1][1][0]-R[0][1][0];d=R[-1][1][1]['dom']-R[0][1][1]['dom']
        print('przyrost sterty między 1. a ostatnim okrążeniem:',round(g,2),'MB; DOM:',d,'; błędów strony:',len(err),err[:2])
        print('WYNIK:', 'OK' if g<8 and d<200 and not err else 'UWAGA')
        await b.close()
asyncio.run(main())
