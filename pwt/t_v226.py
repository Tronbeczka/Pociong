# Wersja 226: auto na zdjęciach większe – najmniej 20 px szerokości (w wersji 225: 12 px); powyżej prawdziwy rozmiar.
# APP=/tmp/app/v226.html VER="wersja 226" python3 t_v226.py
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v226.html');VER=os.environ.get('VER','wersja 226')
CAR="""()=>{const e=$('carIcon'),top=getComputedStyle($('carTopW')).display!=='none',q=proj(carGeo.lat,carGeo.lon);let W=null;
  if(top){const t=$('carTop'),D=carTopD,M=new DOMMatrix(getComputedStyle(t).transform),m=D.m,a=M.transformPoint(new DOMPoint(m,m)),b=M.transformPoint(new DOMPoint(m+D.Wu,m)),c=M.transformPoint(new DOMPoint(m,m+D.Lu));W=[Math.hypot(b.x-a.x,b.y-a.y),Math.hypot(c.x-a.x,c.y-a.y)]}
  return {s:vf.s,k:q.k,top,w:parseFloat(e.style.width),bw:e.getBoundingClientRect().width,W,cm:CARMIN}}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true','wxMap':'false'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1500)
        await G.waitHR(pg,40);await pg.wait_for_timeout(800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        c=await pg.evaluate(CAR);P('3D 2,8 px/m:',c)
        t('najmniejsza szerokość auta na zdjęciach: 20 px (w wersji 225: 12 px)',c['cm']==20,c['cm'])
        t('3D (2,8 px/m): ikona auta 20/0,76 = 26,3 px szerokości (auto 20 px; prawdziwe byłoby %.1f px)'%(1.8*c['s']*c['k']),not c['top'] and abs(c['w']-20/.76)<.15 and abs(c['bw']-20/.76)<1,c)
        await pg.screenshot(path='/tmp/shots/v226_3d.png')
        await cam(pg,None,0);await pg.wait_for_timeout(2500)
        c=await pg.evaluate(CAR);P('2D 2,8 px/m:',c)
        t('widok z góry (2,8 px/m): auto z góry 20 px szerokości, proporcje zachowane (sedan 1,8 × 4,7 m)',c['top'] and abs(c['W'][0]-20)<=.6 and abs(c['W'][1]/c['W'][0]-4.7/1.8)<.05,c)
        await pg.screenshot(path='/tmp/shots/v226_2d.png')
        for sv,real in ((9,False),(16,True),(30,True)):
            await pg.evaluate("(v)=>{setZoom(v/scaleBase)}",sv);await pg.wait_for_timeout(2500)
            c=await pg.evaluate(CAR);exp=max(20,1.8*c['s']*c['k'])
            P('2D %d px/m:'%sv,c)
            t('widok z góry, %d px/m: %s'%(sv,'prawdziwy rozmiar auta (%.1f px)'%(1.8*c['s']) if real else 'jeszcze najmniejsza szerokość 20 px (prawdziwa %.1f px)'%(1.8*c['s'])),c['top'] and abs(c['W'][0]-exp)<=.8,c)
        await cam(pg,None,50);await pg.evaluate("()=>{setZoom(16/scaleBase)}");await pg.wait_for_timeout(2500)
        c=await pg.evaluate(CAR);exp=max(20,1.8*c['s']*c['k'])/.76
        t('3D (16 px/m): ikona w prawdziwym rozmiarze (auto %.1f px)'%(exp*.76),not c['top'] and abs(c['w']-exp)<.15 and exp*.76>20,c)
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1500)
        await cam(pg,1.0,50);await pg.wait_for_timeout(2000)
        c=await pg.evaluate(CAR);ex=await pg.evaluate("()=>{const zf=Math.max(.36,Math.min(1,scaleCur/.85));return 96*zf}")
        t('bez zdjęć: ikona auta jak dotąd (najmniejsza szerokość dotyczy tylko zdjęć)',not c['top'] and abs(c['bw']-ex)<1.5,(c,ex))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
