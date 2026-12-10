# Wersja 235: światła auta nocą – snop reflektorów przed autem, czerwona poświata lamp za autem (na ziemi), lampy tylne świecą; w dzień bez zmian.
# APP=/tmp/app/v235.html VER="wersja 235" python3 t_v235.py
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v235.html');VER=os.environ.get('VER','wersja 235')
XL,XO=51.1378168,17.0679643
BEAM="""()=>{const W=innerWidth,H=innerHeight;mx.clearRect(0,0,W,H);carBeams();   // same światła na pustej nakładce
  const el=$('carIcon'),q0=proj(carGeo.lat,carGeo.lon),D=carTopD||carTopBuild(),Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k),Wm=Lm*D.W/D.L;
  const h=rad(carHdG),fE=Math.sin(h),fN=Math.cos(h),rE=Math.cos(h),rN=-Math.sin(h),cl=111195*Math.cos(rad(carGeo.lat));
  const P=(a,b)=>proj(carGeo.lat+(fN*a+rN*b)/111195,carGeo.lon+(fE*a+rE*b)/cl);
  const k=mk.width/W,px=q=>{if(!q)return null;const d=mx.getImageData(Math.round(q.x*k),Math.round(q.y*k),1,1).data;return [d[0],d[1],d[2],d[3]]};
  const rear=tiltDeg>8&&!carTopOn,o=rear?Lm*.33:0,bk=rear?-Lm*.15:-Lm*.6;   // od wersji 236 w widoku 3D (auto z tyłu) światła liczone od tyłu auta: snop dalej, poświata tuż za tyłem
  const out={on:carBeamOn,front:px(P(Lm*.75+o,Wm*.32)),mid:px(P(Lm*1.6+o,0)),far:px(P(Lm*3.4+o,0)),side:px(P(Lm*1.1+o,Wm*3.2)),back:px(P(bk,0)),Lm:Math.round(Lm*10)/10,Wm:Math.round(Wm*10)/10};
  mx.clearRect(0,0,W,H);return out}"""
TL="()=>[...$('carIcon').querySelectorAll('.tl')].map(e=>getComputedStyle(e).fill)"
async def main():
    async with async_playwright() as p:
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary']);hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360;DST=at(700)
        R={}
        for mode in ('night','day'):
            b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'false','wxMap':'false'},night=mode=='night')
            await pg.evaluate("(n)=>{if(night!==n){night=n;applyNight()}}",mode=='night')
            await goto(pg,la,lo,hd=hd,speed=0,zoom=1.6,tilt=0,wait=1000)
            if mode=='night':t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            await plan(pg,DST[0],DST[1]);await pg.wait_for_timeout(4000)
            for _ in range(3):await fix(pg,la,lo,hd,12);await pg.wait_for_timeout(400)
            for nm,zoom,tilt in (('2d',2.2,0),('3d',1.5,50)):
                await cam(pg,zoom,tilt);await pg.wait_for_timeout(2000)
                r=await pg.evaluate(BEAM);R[mode+nm]=r;P(mode,nm,r)
            tl=await pg.evaluate(TL)
            await pg.evaluate("()=>{$('carIcon').classList.add('brk')}");await pg.wait_for_timeout(500)
            tlb=await pg.evaluate(TL);bk=await pg.evaluate(BEAM);await pg.evaluate("()=>{$('carIcon').classList.remove('brk')}")
            await cam(pg,2.2,0);await pg.wait_for_timeout(1500)
            tt=await pg.evaluate("()=>[...$('carTop').querySelectorAll('.tl')].map(e=>getComputedStyle(e).fill)")
            R[mode+'tl']=(tl,tlb,tt,bk);P(mode,'lampy',tl,tlb,tt,'hamowanie:',bk['back'])
            if mode=='night':
                await pg.evaluate("()=>{document.body.classList.add('nofix')}");await pg.wait_for_timeout(200)
                nf=await pg.evaluate(BEAM);await pg.evaluate("()=>{document.body.classList.remove('nofix')}")
                t('bez pozycji GPS (szare auto): bez świateł',not nf['on'] and nf['front'][3]==0,nf)
            t('brak błędów strony (%s)'%mode,not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
            await b.close()
        warm=lambda c:c and c[3]>=40 and c[0]>=230 and c[1]>=215 and c[2]>=180
        for nm in ('2d','3d'):
            r=R['night'+nm]
            t('noc %s: snop reflektorów przed autem (ciepła biel), dalej słabnie, poza nim i za jego końcem pusto'%nm,r['on'] and warm(r['front']) and r['mid'][3]>0 and r['mid'][3]<r['front'][3] and r['far'][3]==0 and r['side'][3]==0,r)
            t('noc %s: czerwona poświata lamp na drodze za autem'%nm,r['back'] and r['back'][3]>=20 and r['back'][0]>=230 and r['back'][1]<=60,r['back'])
            d=R['day'+nm]
            t('dzień %s: bez świateł (jak dotąd)'%nm,(not d['on']) and d['front'][3]==0 and d['back'][3]==0,d)
        tl,tlb,tt,bk=R['nighttl']
        t('noc: lampy tylne świecą (klosz jaśniejszy), trzy na ikonie z tyłu',len(tl)==3 and all(x=='rgb(232, 34, 43)' for x in tl),tl)
        t('noc: hamowanie – lampy jak dotąd przy hamowaniu (najjaśniejsze), poświata za autem mocniejsza',all(x=='rgb(255, 48, 48)' for x in tlb) and bk['back'][3]>R['night3d']['back'][3],(tlb,bk['back'],R['night3d']['back']))
        t('noc: auto z góry – lampy tylne świecą',tt and all(x=='rgb(232, 34, 43)' for x in tt),tt)
        tl,tlb,tt,bk=R['daytl']
        t('dzień: lampy tylne jak dotąd (klosze #b8121a, trzecie światło stopu #8e1218; przy hamowaniu jasne)',tl==['rgb(142, 18, 24)','rgb(184, 18, 26)','rgb(184, 18, 26)'] and all(x=='rgb(255, 48, 48)' for x in tlb) and all(x=='rgb(184, 18, 26)' for x in tt),(tl,tlb,tt))
    t.end()
if __name__=='__main__':asyncio.run(main())
