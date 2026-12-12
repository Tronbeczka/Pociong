# Przegląd błędów: długa jazda po trasie z przełączaniem trybów; na końcu dziennik błędów aplikacji (errLog – błędy złapane przez try/catch),
# błędy strony i ostrzeżenia konsoli. python3 x236soak.py APP [orto|vec] [noc 0/1]
import asyncio,sys,os,math,json,io,re,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
APP=sys.argv[1] if len(sys.argv)>1 else '';MODE=sys.argv[2] if len(sys.argv)>2 else 'orto';NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
A=(51.1079,17.0385);B=(51.0905,17.0680)   # Rynek → południowy wschód (przez przejazdy)
async def geo(route,req):
    u=req.url
    if 'HighResolution' in u:return await route.fulfill(status=404,body='')
    m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
    if not m:return await route.fulfill(status=400,body='')
    z,y,x=map(int,m.groups())
    if z>=16:body=aer.tile(z,x,y)
    else:
        b=io.BytesIO();aer._noise().save(b,'JPEG',quality=80);body=b.getvalue()
    return await route.fulfill(status=200,content_type='image/jpeg',headers={'Cache-Control':'no-store'},body=body)
async def main():
    import osrm
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{A[1]},{A[0]};{B[1]},{B[0]}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co);P('trasa',round(cum[-1]),'m')
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],night=NIGHT,app=APP,ls={'ortoOn':'true' if MODE=='orto' else 'false','wxMap':'false'},routes=[('https://mapy.geoportal.gov.pl/**',geo)] if MODE=='orto' else None)
        warns=[]
        pg.on('console',lambda m:warns.append(m.type+': '+m.text[:240]) if m.type in ('warning','error') and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
        if MODE=='orto':
            await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
        la,lo,h=at(0)
        await goto(pg,la,lo,hd=h,speed=0,zoom=None,tilt=None,wait=1500)
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000)
        d=0;k=0;SP=12;t0=time.time()
        acts=[("()=>{setZoom(1.0)}",'zoom 1'),("()=>{tiltDeg=0;applyRot()}",'2D'),("()=>{setZoom(3.5)}",'zoom 3.5'),("()=>{tiltDeg=50;applyRot()}",'3D'),
              ("()=>{night=!night;applyNight()}",'noc'),("()=>{$('setfab').click()}",'ustawienia'),("()=>{try{closeSettings()}catch(e){$('setfab').click()}}",'zamknij'),
              ("()=>{setZoom(.3)}",'zoom .3'),("()=>{setZoom(2.4)}",'zoom 2.4'),("()=>{night=!night;applyNight()}",'dzień'),
              ("()=>{const e=$('ortoCb');e.checked=!e.checked;e.onchange()}",'zdjęcia przełącz'),("()=>{const e=$('ortoCb');e.checked=!e.checked;e.onchange()}",'zdjęcia wróć'),
              ("()=>{try{$('recenter').click()}catch(e){}}",'wyśrodkuj'),("()=>{try{$('tilt').click()}catch(e){}}",'przycisk 2D/3D'),("()=>{try{$('tilt').click()}catch(e){}}",'przycisk 2D/3D')]
        ai=0
        while d<cum[-1]-40:
            la,lo,h=at(d);sp=SP if (k%23)<19 else 2
            await fix(pg,la,lo,h,sp);await pg.wait_for_timeout(450)
            if k%6==5 and ai<len(acts):
                js,nm=acts[ai];ai+=1
                pre=await pg.evaluate("()=>[!!document.getElementById('ortoCb'),document.querySelectorAll('#ortoCb').length,(document.activeElement||{}).id||'',location.href.slice(-30)]")
                try:await pg.evaluate(js)
                except Exception as e:P('akcja',nm,'błąd',str(e)[:120],pre)
                if os.environ.get('DBG'):P(nm,pre)
            d+=sp;k+=1
        await pg.wait_for_timeout(1500)
        el=await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w,e.n])")
        perf=await pg.evaluate("()=>{try{return typeof perfStats==='function'?perfStats():null}catch(e){return null}}")
        P('czas',round(time.time()-t0),'s, odczytów',k,'akcji',ai)
        P('== errLog (%d)'%len(el));[P('  ',x) for x in el]
        P('== błędy strony / konsola (%d)'%len(logs));[P('  ',x) for x in logs[:30]]
        P('== ostrzeżenia konsoli (%d)'%len(warns));[P('  ',x) for x in sorted(set(warns))[:30]]
        await pg.screenshot(path=f'/tmp/shots/x236soak_{MODE}{"_n" if NIGHT else ""}.png')
        await b.close()
if __name__=='__main__':asyncio.run(main())
