# Wersja 360: stare dane mapy nie zostają w pamięci – po przejechaniu w inne miejsce (nowe dane mapy) i sprzątaniu pamięci poprzednie dane znikają;
# wyniki linii pasów i znaki przejść trzymają numer danych, a nie dane; pamięć po dwóch przejazdach tej samej trasy nie rośnie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v360.html');VER=os.environ.get('VER','wersja 360')
async def gc(pg,cdp):
    for _ in range(3):
        await cdp.send('HeapProfiler.collectGarbage');await pg.wait_for_timeout(300)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        cdp=await pg.context.new_cdp_session(pg)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=1500)
        for _ in range(40):
            r=await pg.evaluate("()=>({ll:LL.res.size,ln:LANEW.size,haz:(signs&&signs.haz||[]).filter(s=>s.zD!=null).length})")
            if r['ll']>20 and r['haz']>0:break
            await pg.wait_for_timeout(500)
        t('przygotowanie: policzone linie pasów i dopasowane przejścia dla pieszych',r['ll']>20 and r['haz']>0,r)
        q=await pg.evaluate("()=>{let withD=0,n=0;for(const r of LL.res.values()){n++;if(r&&r.D)withD++}const hz=(signs.haz||[]).filter(s=>s.zD!=null);return {n,withD,zObj:hz.filter(s=>typeof s.zD==='object').length,zNum:hz.filter(s=>typeof s.zD==='number').length}}")
        t('wyniki linii pasów bez odwołań do całych danych mapy, znaki przejść z numerem danych',q['n']>0 and q['withD']==0 and q['zObj']==0 and q['zNum']>0,q)
        await pg.evaluate("()=>{window.__wr=new WeakRef(vecData);window.__u0=vecData.uid||0;class OldVecMarker{};vecData.__mark=new OldVecMarker()}")
        # przejazd daleko (inne dane mapy) – „pół godziny później”, żeby skok nie był odrzucony jako błąd GPS
        await pg.evaluate("()=>{window.__T=(window.__T||Date.now())+1800000}")
        await goto(pg,51.0300,16.7700,hd=0,speed=0,zoom=2.4,tilt=50,wait=1500)
        for _ in range(40):
            if await pg.evaluate("()=>!!vecData&&dist(vecData.lat,vecData.lon,51.03,16.77)<1500"):break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(3000);await gc(pg,cdp)
        gone=await pg.evaluate("()=>window.__wr.deref()===undefined")
        if not gone:
            chunks=[]
            cdp.on('HeapProfiler.addHeapSnapshotChunk',lambda e:chunks.append(e['chunk']))
            await cdp.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False})
            open('/tmp/pwt/out/snap360.heapsnapshot','w').write(''.join(chunks));print('zrzut',sum(len(c) for c in chunks)//1048576,'MB',flush=True)
        t('po przejeździe w inne miejsce i sprzątaniu pamięci poprzednie dane mapy usunięte z pamięci',gone,gone)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
