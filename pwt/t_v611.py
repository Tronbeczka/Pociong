# Wersja 611: granica strefy czystego transportu na mapie – przerywana zielona linia (strefa zapowiedziana – szara); znika po wyłączeniu stref
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v611.html');VER=os.environ.get('VER','wersja 611')
OUT='/tmp/shots/v611';os.makedirs(OUT,exist_ok=True)
def zone(la,lo,dy,dx,**tags):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
# piksele w kolorze linii w okienku wokół środka zachodniego boku strefy (na kanwie warstwy znaczników)
PIX="""(a)=>{const q=proj(a.la,a.lo);if(!q)return {q:null};const cv=mx.canvas,k=cv.width/cv.clientWidth,g=cv.getContext('2d');
  const x0=Math.round((q.x-16)*k),y0=Math.round((q.y-16)*k),w=Math.round(32*k),d=g.getImageData(x0,y0,w,w).data;let n=0;
  for(let i=0;i<d.length;i+=4){const r=d[i],G=d[i+1],b=d[i+2];if(Math.abs(r-a.c[0])<28&&Math.abs(G-a.c[1])<28&&Math.abs(b-a.c[2])<28)n++}
  return {q:[Math.round(q.x),Math.round(q.y)],n}}"""
GREEN=[31,138,76];GRAY=[107,118,134]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=1200)
        LA,LO,DY,DX=51.1079,17.0385+.0016,.0018,.0012   # zachodni bok ok. 30 m na zachód od auta
        e=(LA+DY*.5,LO-DX)
        r0=await pg.evaluate(PIX,{'la':e[0],'lo':e[1],'c':GREEN})
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX)]);await pg.wait_for_timeout(700)
        r1=await pg.evaluate(PIX,{'la':e[0],'lo':e[1],'c':GREEN})
        await pg.screenshot(path=f'{OUT}/t_map_{VER.split()[-1]}.png')
        t('strefa na mapie: zielona przerywana granica (piksele w kolorze linii przy boku strefy)',bool(r1['q']) and r1['n']>=60 and r1['n']>r0['n']+50,(r0,r1))
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'))}");await pg.wait_for_timeout(600)
        r2=await pg.evaluate(PIX,{'la':e[0],'lo':e[1],'c':GREEN})
        t('strefy wyłączone – bez granicy',r2['n']<=r0['n']+10,(r0,r2))
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=true;e.dispatchEvent(new Event('change'))}")
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX,start_date='2099-03-01')]);await pg.wait_for_timeout(700)
        r3=await pg.evaluate(PIX,{'la':e[0],'lo':e[1],'c':GRAY});r3g=await pg.evaluate(PIX,{'la':e[0],'lo':e[1],'c':GREEN})
        t('strefa zapowiedziana – szara granica',r3['n']>=60 and r3g['n']<=r0['n']+10,(r3,r3g))
        # widok 3D (nachylony) i obrót – rysowanie bez błędów
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX)])
        await goto(pg,51.1079,17.0385,hd=75,speed=8,zoom=1,tilt=60,wait=900)
        await pg.screenshot(path=f'{OUT}/t_map3d_{VER.split()[-1]}.png')
        q=await pg.evaluate("()=>({err:(typeof errLog!=='undefined'?errLog:[]).filter(e=>/strefy czystego/.test(e.s||'')).length,pf:PF_L.some(x=>x[0]==='drawSct')})")
        t('widok 3D: bez błędów rysowania; warstwa w pomiarze szybkości',q['err']==0 and q['pf'],q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
