# Wersja 615: napis „Strefa czystego transportu” przy granicy strefy na mapie (punkt granicy najbliższy środka ekranu; zapowiedziana – „… od …”, szara);
# bez napisu, gdy granicy nie widać albo strefy są wyłączone
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v615.html');VER=os.environ.get('VER','wersja 615')
OUT='/tmp/shots/v615';os.makedirs(OUT,exist_ok=True)
def zone(la,lo,dy,dx,**tags):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
LAB="""(a)=>{const L=drawSct.lab;if(!L)return null;const A=proj(a.a[0],a.a[1]),B=proj(a.b[0],a.b[1]);let d=null;
  if(A&&B){const dx=B.x-A.x,dy=B.y-A.y,l=dx*dx+dy*dy;let t=l?((L.x-A.x)*dx+(L.y-A.y)*dy)/l:0;t=Math.max(0,Math.min(1,t));d=Math.hypot(A.x+t*dx-L.x,A.y+t*dy-L.y)}
  const cv=mx.canvas,k=cv.width/cv.clientWidth,g=cv.getContext('2d'),D=g.getImageData(Math.round((L.x-L.w/2+4)*k),Math.round((L.y-6)*k),Math.round((L.w-8)*k),Math.round(12*k)).data;
  let n=0,c=0;for(let i=0;i<D.length;i+=4){c++;if(Math.abs(D[i]-a.c[0])<26&&Math.abs(D[i+1]-a.c[1])<26&&Math.abs(D[i+2]-a.c[2])<26)n++}
  return {t:L.t,x:Math.round(L.x),y:Math.round(L.y),w:Math.round(L.w),d:d==null?null:Math.round(d),fill:Math.round(n/c*100)}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=1200)
        LA,LO,DY,DX=51.1079,17.0385+.0016,.0018,.0012
        W=((LA-DY,LO-DX),(LA+DY,LO-DX))   # zachodni bok (widoczny na ekranie)
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX)]);await pg.wait_for_timeout(700)
        r=await pg.evaluate(LAB,{'a':W[0],'b':W[1],'c':[31,138,76]})
        await pg.screenshot(path=f'{OUT}/t_lab_{VER.split()[-1]}.png')
        t('napis „Strefa czystego transportu” na granicy (linia przechodzi przez plakietkę; przy brzegu ekranu plakietka przesunięta do środka), zielona plakietka',bool(r) and r['t']=='Strefa czystego transportu' and r['d'] is not None and r['d']<=r['w']/2-12 and r['fill']>=35,r)
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'))}");await pg.wait_for_timeout(500)
        t('strefy wyłączone – bez napisu',await pg.evaluate("()=>drawSct.lab")is None)
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=true;e.dispatchEvent(new Event('change'))}")
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX,start_date='2099-03-01')]);await pg.wait_for_timeout(700)
        r=await pg.evaluate(LAB,{'a':W[0],'b':W[1],'c':[107,118,134]})
        t('strefa zapowiedziana: „Strefa czystego transportu od 1 marca 2099”, szara',bool(r) and r['t']=='Strefa czystego transportu od 1 marca 2099' and r['fill']>=35,r)
        # granica daleko poza ekranem – bez napisu
        await pg.evaluate(INJ,[zone(LA+.05,LO,DY,DX)]);await pg.wait_for_timeout(700)
        t('granica poza ekranem – bez napisu',await pg.evaluate("()=>drawSct.lab")is None)
        # noc
        await pg.evaluate("()=>{night=true;applyNight()}")
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX)]);await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{OUT}/t_lab_night_{VER.split()[-1]}.png')
        t('noc – napis jest',await pg.evaluate("()=>!!drawSct.lab"))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
