# Wersja 227: rozmiar auta jak przed wersją 225 (pierwotny), także na zdjęciach; auto z góry zamiast strzałki i bliższe przybliżenie zostają.
# Rozmiar ikony jak w wersji 224: bez trasy 96 px (mniej przy oddaleniu poniżej 0,85 px/m), na trasie 80% szerokości rysowanej drogi (30–96 px).
# APP=/tmp/app/v227.html VER="wersja 227" python3 t_v227.py
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v227.html');VER=os.environ.get('VER','wersja 227')
CAR="""()=>{const e=$('carIcon'),top=getComputedStyle($('carTopW')).display!=='none',q=proj(carGeo.lat,carGeo.lon),r=e.getBoundingClientRect(),s=scaleCur,zf=Math.max(.36,Math.min(1,s/.85)),Rr=rw('tr',s);
  let W=null;if(top){const t=$('carTop'),D=carTopD,M=new DOMMatrix(getComputedStyle(t).transform),m=D.m,a=M.transformPoint(new DOMPoint(m,m)),b=M.transformPoint(new DOMPoint(m+D.Wu,m)),c=M.transformPoint(new DOMPoint(m,m+D.Lu));W=[Math.hypot(b.x-a.x,b.y-a.y),Math.hypot(c.x-a.x,c.y-a.y)]}
  return {s,top,show:ortoShow,route:!!route,w:parseFloat(e.style.width)||e.offsetWidth,h:parseFloat(e.style.height)||e.offsetHeight,bw:r.width,W,exp:route?Math.round(Math.max(30,Math.min(96*zf,Rr*.8))):(zf<1?Math.round(Math.max(30,96*zf)):96),
    acc:getComputedStyle($('carAcc')||e).fontSize,cls:e.className,carmin:typeof CARMIN!=='undefined'}}"""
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
        R=[]
        for sv in (2.8,20,40):
            await pg.evaluate("(v)=>{setZoom(v/scaleBase)}",sv);await pg.wait_for_timeout(2500)
            c=await pg.evaluate(CAR);R.append((sv,c));P('3D %s px/m bez trasy:'%sv,c)
        t('zdjęcia, 3D bez trasy: ikona auta w pierwotnym rozmiarze 96 × 77 px przy 2,8 / 20 / 40 px/m',all(c['show'] and not c['top'] and abs(c['bw']-96)<1 and abs(c['h']-77)<1 for sv,c in R),[(sv,c['bw'],c['h']) for sv,c in R])
        t('bez najmniejszej szerokości z wersji 226 (zmienna usunięta), dodatek i tablica jak dawniej',not R[0][1]['carmin'] and R[0][1]['acc']=='19px' and 'sm' not in R[0][1]['cls'].split(),R[0][1])
        await pg.evaluate("()=>{setZoom(1)}");await pg.wait_for_timeout(1500)
        await cam(pg,None,0);await pg.wait_for_timeout(2500)
        c=await pg.evaluate(CAR);P('2D bez trasy:',c)
        t('widok z góry: auto z góry długie jak szeroka ikona (96 px), proporcje modelu',c['top'] and abs(c['W'][1]-96)<=1 and abs(c['W'][1]/c['W'][0]-4.7/1.8)<.05,c)
        # z trasą: ikona 80% szerokości rysowanej drogi (30–96 px), jak w wersji 224
        await cam(pg,1.0,50);await pg.wait_for_timeout(1000)
        for k_ in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(400)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(5000)
        for sv in (2.8,8):
            await pg.evaluate("(v)=>{setZoom(v/scaleBase)}",sv);await pg.wait_for_timeout(2500)
            c=await pg.evaluate(CAR);P('3D %s px/m z trasą:'%sv,c)
            t('zdjęcia, 3D z trasą (%s px/m): ikona jak w wersji 224 (%d px – 80%% rysowanej drogi, 30–96 px)'%(sv,c['exp']),c['route'] and c['show'] and not c['top'] and abs(c['w']-c['exp'])<.5,c)
        await pg.screenshot(path='/tmp/shots/v227_3d_route.png')
        await cam(pg,None,0);await pg.wait_for_timeout(2500)
        c=await pg.evaluate(CAR);P('2D z trasą:',c)
        t('widok z góry z trasą: auto z góry długie jak szeroka ikona (%d px)'%c['exp'],c['top'] and abs(c['W'][1]-c['w'])<=1,c)
        await pg.screenshot(path='/tmp/shots/v227_2d_route.png')
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
