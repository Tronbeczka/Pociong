# Wersja 622: granica strefy czystego transportu także w widoku z daleka (przegląd całej trasy) – strefa ok. 70 km od środka widoku
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v622.html');VER=os.environ.get('VER','wersja 622')
OUT='/tmp/shots/v622';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.10,19.10)   # trasa testowa na wschód, ok. 145 km
def zone(la,lo,dy,dx):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':{'name':'Strefa Czystego Transportu','start_date':'2024-01-01'},'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0]+(B[0]-A[0])*k/60,A[1]+(B[1]-A[1])*k/60) for k in range(61)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','mopOn':'false','pkOn':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate(INJ,[zone(B[0],B[1]-.05,.03,.045)])   # strefa przy końcu trasy
        await plan(pg,*B)
        for _ in range(40):
            if await pg.evaluate("()=>!!(route&&route.pts&&route.len>100000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        n0=await pg.evaluate("()=>drawSct.n")
        await pg.evaluate("()=>{routeOverview()}");await pg.wait_for_timeout(1800)
        r=await pg.evaluate("()=>{const c=vf.cam;return {n:drawSct.n,lab:drawSct.lab,cam:[+c.lat.toFixed(3),+c.lon.toFixed(3)],q:(()=>{const q=proj(51.10,19.05);return q&&[Math.round(q.x),Math.round(q.y)]})(),W:vpW(),H:vpH()}}")
        await pg.screenshot(path=f'{OUT}/t_ovw_{VER.split()[-1]}.png')
        on=r['q'] and 0<r['q'][0]<r['W'] and 0<r['q'][1]<r['H']
        t('przegląd trasy (strefa ok. 70 km od środka widoku, na ekranie): granica strefy narysowana',bool(on) and r['n']==1,(n0,r))
        t('z daleka mała strefa – bez napisu (nie zasłania celu i trasy)',r['lab'] is None,r)
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'))}");await pg.wait_for_timeout(500)
        t('strefy wyłączone – bez granicy',await pg.evaluate("()=>drawSct.n")==0)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
