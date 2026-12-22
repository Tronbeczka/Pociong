# Wersja 349: tryb HUD – ograniczenie prędkości (czerwony pierścień), prędkość na czerwono po przekroczeniu, czas i godzina przyjazdu;
# w pionie i w poziomie (także „120” przy ograniczeniu i długiej odległości) wszystko na ekranie, bez nakładania; bez trasy – bez linii przyjazdu
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v349.html');VER=os.environ.get('VER','wersja 349')
SET="""(a)=>{updLimit=()=>{};const L=$('lim');L.style.display=a.v?'flex':'none';L.classList.toggle('imp',!!a.imp);$('limv').textContent=a.v||'';
  $('speed').classList.toggle('over',!!a.over);$('spd').textContent=a.spd;if(a.dist)$('dist').textContent=a.dist}"""
M="""()=>{const H=$('hud'),l=$('hudLim'),r=l.getBoundingClientRect(),tr=$('hudTrip');
  const inV=q=>q.left>=-1&&q.top>=-1&&q.right<=innerWidth+1&&q.bottom<=innerHeight+1;
  const ov=(a,b)=>!(a.right<=b.left+1||b.right<=a.left+1||a.bottom<=b.top+1||b.bottom<=a.top+1);
  const ids=['hudTop','hudSpd','hudU','hudMsg','hudSub','hudTrip'],R={};ids.forEach(id=>R[id]=$(id).getBoundingClientRect());
  const vis=!l.hidden&&getComputedStyle(l).display!=='none';
  return {vis,txt:l.textContent,imp:l.classList.contains('imp'),over:H.classList.contains('over'),col:getComputedStyle($('hudSpd')).color,
    limIn:!vis||inV(r),limOv:vis&&ids.some(id=>R[id].width>0&&ov(r,R[id])),trip:tr.textContent,tripVis:getComputedStyle(tr).display!=='none'&&R.hudTrip.height>0,
    allIn:ids.every(id=>!R[id].width||inV(R[id])),out:ids.filter(id=>R[id].width&&!inV(R[id]))}}"""
RED='rgb(255, 82, 82)'
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H,spd,lim,dist in ((390,844,'62','50',None),(844,390,'120','90','12,5 km'),(640,360,'120','90','12,5 km'),(320,568,'120','90','12,5 km')):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==390:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{$('hudBtn').onclick()}");await pg.wait_for_timeout(500)
            await pg.evaluate(SET,{'v':lim,'imp':False,'over':True,'spd':spd,'dist':dist});await pg.wait_for_timeout(600)
            r=await pg.evaluate(M)
            t(f'{W}×{H}: ograniczenie {lim} widoczne w HUD, prędkość {spd} na czerwono',r['vis'] and r['txt']==lim and r['over'] and r['col']==RED and not r['imp'],r)
            t(f'{W}×{H}: znak na ekranie i bez nakładania na prędkość, odległość i komunikat; wszystko na ekranie',r['limIn'] and not r['limOv'] and r['allIn'],r)
            t(f'{W}×{H}: pod komunikatem czas do celu i godzina przyjazdu',r['tripVis'] and ' min' in r['trip'] and 'przyjazd' in r['trip'],r)
            if W==390:
                await pg.evaluate(SET,{'v':'50','imp':True,'over':False,'spd':'48'});await pg.wait_for_timeout(600)
                r=await pg.evaluate(M)
                t('ograniczenie z przepisów (bez znaku na drodze) – przerywany pierścień; bez przekroczenia prędkość biała',r['vis'] and r['imp'] and not r['over'] and r['col']!=RED,r)
                await pg.evaluate(SET,{'v':None,'over':False,'spd':'48'});await pg.wait_for_timeout(600)
                r=await pg.evaluate(M)
                t('bez znanego ograniczenia – bez znaku',not r['vis'] and not r['over'],r)
                await pg.evaluate("()=>{$('hudX').click();clearRoute()}");await pg.wait_for_timeout(500)
                await pg.evaluate("()=>{$('hudBtn').onclick()}");await pg.wait_for_timeout(700)
                r=await pg.evaluate(M)
                t('bez trasy – bez linii przyjazdu',not r['tripVis'] and r['trip']=='',r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
