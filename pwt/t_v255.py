# Wersja 255: ostry zakręt przed nami – okienko ze znakiem A-1/A-2 i jedna zapowiedź, tylko gdy jedziemy za szybko jak na łuk
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v255.html');VER=os.environ.get('VER','wersja 255')
OUT='/tmp/shots/v255';os.makedirs(OUT,exist_ok=True)
LA0,LO0=51.0500,16.9000   # okolica bez zabudowy (Muchobór / Bielany)
K=111195*math.cos(math.radians(LA0))
def P(n,e):return (LA0+n/111195,LO0+e/K)
def build(R1,ang1,R2):
    """prosto na północ 900 m, łuk w prawo (promień R1, kąt ang1), prosto 700 m, łuk w lewo (promień R2, 90°), prosto 500 m"""
    pts=[];n=e=0.0;h=0.0
    def go(L):
        nonlocal n,e
        for _ in range(int(L/10)):n+=10*math.cos(math.radians(h));e+=10*math.sin(math.radians(h));pts.append(P(n,e))
    def arc(R,a):
        nonlocal n,e,h
        st=5 if a>0 else -5
        for _ in range(int(abs(a)/5)):
            L=R*math.radians(5);hh=h+st/2;n+=L*math.cos(math.radians(hh));e+=L*math.sin(math.radians(hh));h+=st;pts.append(P(n,e))
    pts.append(P(0,0));go(900);arc(R1,ang1);go(700);arc(R2,-90);go(500)
    return pts
# (bez szacowania pozycji „w tunelu” między odczytami testu – liczyłoby się w czasie rzeczywistym, a odczyty testu mają własny zegar)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}try{if(vecData)vecData.spOk=true}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=build(45,90,400)
        cum,at=poly(H.SYNTH_ROUTE)
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA0,lon=LO0,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        la,lo,hh=at(5)
        await goto(pg,la,lo,hd=hh,speed=0,zoom=1,tilt=50,wait=800)
        await plan(pg,*H.SYNTH_ROUTE[-1])
        for _ in range(40):
            if await pg.evaluate("()=>!!(route&&route.len>2000)"):break
            await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}};window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}")
        # droga testowa nie leży na drogach z mapy – ograniczenie prędkości z pobliskiej prawdziwej ulicy (np. 50 km/h w mieście) nie dotyczy jej (Wersja 259: w mieście tylko bardzo ciasne łuki)
        await pg.evaluate("()=>{updLimit=function(){};limV=null}")
        c=await pg.evaluate("()=>{route.along=500;route.off=0;return curveAhead()}")
        t('łuk w prawo (promień 45 m, od 900 m trasy) wykryty z 400 m',c and c['ang']>=55 and 25<=c['R']<=70 and 880<=c['st']<=960,c)
        c2=await pg.evaluate("()=>{route.along=300;route.off=0;return curveAhead()}")
        t('dalej niż ok. 520 m przed autem – jeszcze nie',c2 is None,c2)
        # jazda 90 km/h do łuku
        pts=[at(500+25*i) for i in range(1,17)]   # 525 … 900 m
        await pg.evaluate(FEED,{'pts':pts[:14],'dt':1000,'v':25});await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({on:$('sig').classList.contains('on'),tx:$('sigt').textContent,ic:$('sigi').innerHTML.includes('#ffd600'),along:Math.round(route.along)})")
        t('90 km/h przed łukiem: okienko „Za … m ostry zakręt w prawo” ze znakiem ostrzegawczym',q['on'] and q['tx'].startswith('Za ') and q['tx'].endswith('m ostry zakręt w prawo') and q['ic'],q)
        sd=await pg.evaluate("()=>window.__said.filter(x=>/ostry zakręt/.test(x))")
        t('zapowiedź: „Uwaga, za … metrów ostry zakręt w prawo. Proszę zwolnić.” – jeden raz',len(sd)==1 and sd[0].startswith('Uwaga, za ') and sd[0].endswith('ostry zakręt w prawo. Proszę zwolnić.'),sd)
        await pg.screenshot(path=f'{OUT}/t_curve.png')
        await pg.evaluate(FEED,{'pts':pts[14:],'dt':1000,'v':25});await pg.wait_for_timeout(200)
        sd=await pg.evaluate("()=>window.__said.filter(x=>/ostry zakręt/.test(x))")
        t('bliżej i w łuku – bez drugiej zapowiedzi',len(sd)==1,sd)
        # za łukiem, prosto, 40 km/h przed łagodnym łukiem w lewo (promień 400 m) – nic
        L1=900+45*math.pi/2
        pts=[at(L1+40+25*i) for i in range(1,24)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':25});await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>({on:$('sig').classList.contains('on')&&/zakręt/.test($('sigt').textContent),c:curveAhead()})")
        sd=await pg.evaluate("()=>window.__said.filter(x=>/ostry zakręt/.test(x))")
        t('łagodny łuk (promień 400 m) – bez ostrzeżenia',not q['on'] and len(sd)==1 and (q['c'] is None or q['c']['R']>200),(q,sd))
        # wolna jazda (40 km/h) przed ciasnym łukiem – bez ostrzeżenia; łuk przy manewrze trasy – bez ostrzeżenia
        r=await pg.evaluate("""()=>{const sv={along:route.along,off:route.off,st:route.steps};route.along=500;route.off=0;const c0=curveAhead();route.along=c0.st-200;cvLast=null;
          const slow=curveCheck({speed:11,lat:0,lon:0});cvLast=null;route.along=c0.st-140;const mid=!!curveCheck({speed:16.7,lat:0,lon:0});route.along=c0.st-200;cvLast=null;const fast=!!curveCheck({speed:25,lat:0,lon:0});const R0=c0.R;
          const c=curveAhead();route.steps=[sv.st[0],{type:'turn',mod:'right',off:c.st+20,dist:10},sv.st[sv.st.length-1]];const man=curveAhead();
          route.along=sv.along;route.off=sv.off;route.steps=sv.st;return {slow,mid,fast,man,R0}}""")
        t('40 km/h – bez ostrzeżenia; 60 i 90 km/h – ostrzeżenie (łuk ok. 45 m); łuk przy skręcie trasy – bez ostrzeżenia',r['slow'] is None and r['mid'] and r['fast'] and r['man'] is None and 35<=r['R0']<=55,r)
        await b.close()
    H.SYNTH_ROUTE=None
    t.end()
asyncio.run(main())
