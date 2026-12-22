# pamięć przy postoju z włączoną aplikacją: auto stoi (odczyt GPS co sekundę), aplikacja pracuje (zegary, odświeżanie); pomiar sterty po sprzątaniu
# po 1, 5 i 10 minutach – rosnąca sterta = wyciek w zegarach
import asyncio,sys,os,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];MIN=int(sys.argv[2]) if len(sys.argv)>2 else 10
async def meas(pg,cdp):
    for _ in range(2):
        await cdp.send('HeapProfiler.collectGarbage');await pg.wait_for_timeout(300)
    h=await cdp.send('Runtime.getHeapUsage')
    d=await pg.evaluate("()=>({nodes:document.getElementsByTagName('*').length,ev:typeof BB!=='undefined'?BB.e.length:0,s:typeof BB!=='undefined'?BB.s.length:0})")
    return {'heapMB':round(h['usedSize']/1048576,1),**d}
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        cdp=await pg.context.new_cdp_session(pg)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
        t0=time.time();marks=[1,5,MIN];k=0
        while k<len(marks):
            await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(1000)
            if time.time()-t0>=marks[k]*60:
                print('po',marks[k],'min',await meas(pg,cdp),flush=True);k+=1
        print('błędy strony:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
