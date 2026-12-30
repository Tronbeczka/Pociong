# Wersja 687: ograniczenia prędkości za granicą – maxspeed=CZ:urban/CZ:trunk/SK:motorway/DE:rural/HU:trunk/AT:rural/LT:rural/SI:trunk… (wartości z wiki OSM),
# „none” i „DE:motorway” – bez znaku (dotąd domyślne 120) i bez zapowiedzi zmiany limitu; autostrada bez tagu: D1/M1 – 130, A4 – 140 (jak dotąd);
# limity przy fotoradarach („none” – brak) bez zmian
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v687.html');VER=os.environ.get('VER','wersja 687')
LA,LO=51.1079,17.0385
P=[('CZ:urban',50),('CZ:rural',90),('CZ:trunk',110),('CZ:motorway',130),('CZ:urban_motorway',80),('SK:motorway',130),('SK:trunk',90),('DE:rural',100),('DE:urban',50),
   ('HU:trunk',110),('HU:motorway',130),('AT:rural',100),('AT:motorway',130),('LT:rural',90),('SI:trunk',110),('PL:motorway',140),('PL:rural',90),('50',50),('none',None),('DE:motorway',None),('XX:rural',None)]
SIGN="()=>({vis:getComputedStyle($('lim')).display!=='none',v:$('limv').textContent,imp:$('lim').classList.contains('imp')})"
async def setway(pg,tags):
    # jedna droga przez auto (północ–południe), dane limitów jak z Overpass; potem odczyt GPS
    await pg.evaluate("""(t)=>{const D=vecData,la=D.lat,lo=D.lon,c=last||{lat:la,lon:lo};
      const g=[{lat:c.lat-0.003,lon:c.lon},{lat:c.lat+0.003,lon:c.lon}];
      D.SP=buildSP({elements:[{type:'way',id:1,tags:t,geometry:g}]},la,lo);D.spOk=true;limV=null;limShow=0;limDefAt=0}""",tags)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([s,e])=>{const v=parseMax(s);return v===e||(v==null&&e==null)?null:[s,v,e]}).filter(Boolean)",P)
        t(f'parser limitów: {len(P)} zapisów (CZ, SK, DE, HU, AT, LT, SI, PL; „none” dla fotoradarów – brak)',r==[],r)
        if r:
            await b.close();t.end();return
        q=await pg.evaluate("()=>[parseMaxL('none'),parseMaxL('DE:motorway'),parseMaxL('CZ:urban'),parseMaxL('xx')]")
        t('limit drogi: „none” i „DE:motorway” → 0 (bez ograniczenia), reszta jak w parserze',q==[0,0,50,None],q)
        e=await pg.evaluate("()=>[spEntry({highway:'motorway',ref:'D1'},[[0,0],[0,10]]).v,spEntry({highway:'motorway',ref:'M1;E 60'},[[0,0],[0,10]]).v,spEntry({highway:'motorway',ref:'A4'},[[0,0],[0,10]]).v,spEntry({highway:'motorway',ref:'D 8'},[[0,0],[0,10]]).v,spEntry({highway:'motorway',maxspeed:'none'},[[0,0],[0,10]]).v,spEntry({highway:'primary',maxspeed:'DE:rural'},[[0,0],[0,10]]).v]")
        t('autostrada bez tagu: D1 i M1 – 130, A4 – 140 (jak dotąd), „D 8” – 130; „none” – 0; DE:rural – 100',e==[130,130,140,130,0,100],e)
        await goto(pg,LA,LO,hd=0,speed=20,zoom=1,tilt=50,wait=500)
        for _ in range(60):   # dane mapy i pierwsze dane limitów (z serwera) – potem podmiana na drogę testową (żeby odpowiedź serwera jej nie nadpisała)
            if await pg.evaluate("()=>!!(vecData&&vecData.lat&&vecData.spOk)"):break
            await pg.wait_for_timeout(250)
        await setway(pg,{'highway':'primary','maxspeed':'CZ:trunk'})
        await fix(pg,LA,LO,0,20);await pg.wait_for_timeout(300);s=await pg.evaluate(SIGN)
        t('droga z maxspeed=CZ:trunk – znak „110” (z danych, nie domyślny)',s['vis'] and s['v']=='110' and not s['imp'],s)
        await setway(pg,{'highway':'motorway','maxspeed':'none'})
        await fix(pg,LA+0.0002,LO,0,20);await pg.wait_for_timeout(300);s=await pg.evaluate(SIGN)
        a=await pg.evaluate("()=>limAt(last.lat+0.0005,last.lon,0)")
        t('droga z maxspeed=none (np. niemiecka autostrada) – bez znaku (dotąd domyślne 120), bez zapowiedzi zmiany limitu',not s['vis'] and a is None,(s,a))
        await setway(pg,{'highway':'motorway','ref':'D1'})
        await fix(pg,LA+0.0004,LO,0,20);await pg.wait_for_timeout(300);s=await pg.evaluate(SIGN)
        k694=await pg.evaluate("()=>typeof limMw==='function'")   # od 694 kraj drogi ważniejszy od oznaczenia: „D1” w Polsce (tu – Wrocław) → polskie 140
        t('autostrada D1 bez tagu – „130” (od 694: droga w Polsce – „140”)',s['vis'] and s['v']==('140' if k694 else '130') and not s['imp'],(s,k694))
        await setway(pg,{'highway':'motorway','ref':'A4'})
        await fix(pg,LA+0.0006,LO,0,20);await pg.wait_for_timeout(300);s=await pg.evaluate(SIGN)
        t('autostrada A4 bez tagu – „140” (jak dotąd)',s['vis'] and s['v']=='140' and not s['imp'],s)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
