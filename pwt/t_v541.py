# Wersja 541: „Północ u góry” – domyślnie wyłączone (mapa obraca się z autem jak dotąd); kompas w widoku jazdy włącza: obrót 0°, widok 2D,
# auto na środku ekranu, auto z góry w kierunku jazdy (wschód, południe); ustawienia i głos; przycisk 3D wraca do zwykłego widoku;
# po ręcznym przesunięciu i powrocie – nadal północ u góry; zapamiętane po ponownym uruchomieniu; z trasą – to samo
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v541.html');VER=os.environ.get('VER','wersja 541')
ST="()=>({ap:$('compass').getAttribute('aria-pressed'),nc:$('compass').classList.contains('nu'),nu:typeof northUp!=='undefined'?northUp:null,rot:curRot,tg:tgtRot,tilt:tiltDeg,cy:cyCur,ls:localStorage.getItem('northUp'),top:getComputedStyle($('carTopW')).display,hd:typeof carHdG!=='undefined'?carHdG:null,cb:$('northUp')?$('northUp').checked:null})"
def ang(a):return ((a+540)%360)-180
async def drive(pg,lat,lon,hd,n=6):
    k=111195*math.cos(math.radians(lat))
    for i in range(n):
        d=i*12
        await fix(pg,lat+d*math.cos(math.radians(hd))/111195,lon+d*math.sin(math.radians(hd))/k,hd,12)
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(1200)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=90,speed=12,zoom=1,tilt=50,wait=300)
        await drive(pg,51.1079,17.0385,90)
        s=await pg.evaluate(ST)
        t('domyślnie: mapa obraca się z autem (jazda na wschód – obrót -90°, 3D)',s['nu'] is False and abs(ang(s['rot']+90))<3 and s['tilt']==50 and s['ls'] is None,s)
        await pg.evaluate("()=>{$('compass').click()}");await pg.wait_for_timeout(1800)
        s=await pg.evaluate(ST)
        t('kompas – północ u góry: obrót 0°, 2D, auto na środku, zapamiętane',s['nu'] is True and abs(ang(s['rot']))<1 and s['tilt']==0 and abs(s['cy']-.5)<.01 and s['ls']=='1' and s['cb'] is True,s)
        t('… kompas: aria-pressed i obwódka',s['ap']=='true' and s['nc'],s)
        t('… auto z góry, kierunek jazdy na wschód',s['top']=='block' and s['hd'] is not None and abs(ang(s['hd']-90))<8,s)
        await pg.screenshot(path='/tmp/pwt/out/v541_e.png')
        await drive(pg,51.1081,17.0400,180)
        s=await pg.evaluate(ST)
        t('jazda na południe – mapa się nie obraca, auto w dół',abs(ang(s['rot']))<1 and abs(ang(s['hd']-180))<8,s)
        await pg.screenshot(path='/tmp/pwt/out/v541_s.png')
        await pg.evaluate("()=>{enterFree();panE=300;panN=200}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{recenter()}");await pg.wait_for_timeout(2200)
        s=await pg.evaluate(ST)
        t('po przesunięciu mapy i powrocie do auta – nadal północ u góry',s['nu'] is True and abs(ang(s['rot']))<1 and abs(s['cy']-.5)<.01,s)
        await pg.evaluate("()=>{$('tilt').click()}");await pg.wait_for_timeout(1800)
        s=await pg.evaluate(ST)
        t('przycisk 3D – zwykły widok jazdy (obrót z autem, 3D)',s['nu'] is False and s['tilt']==50 and abs(ang(s['rot']+180))<3 and s['ls']=='0' and s['cb'] is False and s['ap']=='false' and not s['nc'],s)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{window.voiceCmd('północ u góry')}");await pg.wait_for_timeout(1500)
        s=await pg.evaluate(ST);sp=await pg.evaluate("()=>window.__sp.slice()")
        t('głos „północ u góry”',s['nu'] is True and s['tilt']==0 and sp[:1]==['Północ u góry – mapa się nie obraca.'],(s,sp))
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('kierunek jazdy u góry')}");await pg.wait_for_timeout(1500)
        s=await pg.evaluate(ST);sp=await pg.evaluate("()=>window.__sp.slice()")
        t('głos „kierunek jazdy u góry”',s['nu'] is False and s['tilt']==50 and sp[:1]==['Kierunek jazdy u góry – mapa obraca się z autem.'],(s,sp))
        vh=await pg.evaluate("()=>VHELP[VHT.indexOf('Mapa i trasa')].includes('Północ u góry')")
        t('pomoc głosowa – „Północ u góry” w grupie „Mapa i trasa”',vh)
        await pg.evaluate("()=>{openSettings();const c=$('northUp');c.checked=true;c.onchange()}");await pg.wait_for_timeout(300)
        s=await pg.evaluate(ST)
        t('ustawienia – pole „Północ u góry”',s['nu'] is True and s['tilt']==0,s)
        await pg.evaluate("()=>{closeSettings()}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','northUp':'1'})
        await goto(pg,51.1079,17.0385,hd=90,speed=12,zoom=1,tilt=None,wait=300)
        await drive(pg,51.1079,17.0385,90)
        s=await pg.evaluate(ST)
        t('po ponownym uruchomieniu – nadal północ u góry (2D, obrót 0°)',s['nu'] is True and s['tilt']==0 and abs(ang(s['rot']))<1 and s['cb'] is True,s)
        await plan(pg,51.03,16.77)
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!window.planPend&&!window.planMap&&!window.preview"):ok=True;break
            if await pg.evaluate("()=>!!route&&!!window.planPend"):await pg.evaluate("()=>{$('go').click()}")
            await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(1500)
        s=await pg.evaluate(ST)
        t('z trasą – mapa północą do góry, auto z góry',ok and s['nu'] is True and abs(ang(s['rot']))<1 and s['top']=='block',(ok,s))
        await pg.screenshot(path='/tmp/pwt/out/v541_route.png')
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony (po ponownym uruchomieniu)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
