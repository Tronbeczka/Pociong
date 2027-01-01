# Wersja 732: Grecja – od 1 I 2026 w zabudowie 30 (szersze ulice 50): limDefCtry (ulice osiedlowe i lokalne 30, główne w zabudowie – bez znaku, poza zabudową 90),
# buildSP („GR:urban” 30), znak na drodze z „GR:urban” – 30 (pewny); planer Skopje → Saloniki – ramka „30 w zabudowie (na ulicach z co najmniej 2 pasami…)”;
# przypomnienie przed granicą „Limity: 30 w zabudowie (szersze ulice 50), 90 poza, 130 na autostradach.” nie jest ucięte (320×568)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v732.html');VER=os.environ.get('VER','wersja 732')
OUT='/tmp/shots/v732';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v728.py').read();i=src.index('\nasync def main(');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v728.html');VER=os.environ.get('VER','wersja 728')","APP=None;VER=None"),'t728','exec'),M)
K=M['K'];Q=M['Q'];SIGN=M['SIGN']
GRL='Limity prędkości: 30 w zabudowie (na ulicach z co najmniej 2 pasami w jednym kierunku – 50), 90 poza, 110 na drogach ekspresowych, 130 na autostradach.'
GRT='Limity: 30 w zabudowie (szersze ulice 50), 90 poza, 130 na autostradach.'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        q=await pg.evaluate("()=>[limDefCtry('GR','rs',false,37.98,23.73),limDefCtry('GR','rs',true,37.98,23.73),limDefCtry('GR','tr',true,37.98,23.73),limDefCtry('GR','sc',true,37.98,23.73),limDefCtry('GR','pr',true,37.98,23.73),limDefCtry('GR','pr',false,39.6,22.4),parseMax('GR:urban'),parseMax('GR:rural')]")
        if q[0]!=30:
            t('Grecja – w zabudowie 30 (limDefCtry)',False,q);await b.close();t.end();return
        t('limDefCtry: ulice osiedlowe 30 (także poza zabudową), lokalne w zabudowie 30, główne w zabudowie – bez znaku (mogą być wielopasowe), poza zabudową 90; „GR:urban” 30, „GR:rural” 90',q==[30,30,30,None,None,90,30,90],q)
        ok=False
        for _ in range(40):
            if await pg.evaluate("()=>!!(vec&&vecData)"):ok=True;break
            await pg.wait_for_timeout(250)
        s=await pg.evaluate(SIGN,[37.98,23.70,[{'highway':'residential','maxspeed':'GR:urban'},{'highway':'primary','maxspeed':'50'}],10])
        t('znak: ulica z „GR:urban” – 30 (pewny), główna z tagiem 50 – 50',ok and [x[:2] for x in s]==[[30,False],[50,False]],(ok,s))
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,[(42.00,21.43),(41.72,21.78),(41.14,22.50),(41.11,22.56),(40.64,22.94)],f'{nx}-07-15T10:00');z=await pg.evaluate(Q['ZC'])
        gr=[c for c in z['C'] if c and c[0]=='Grecja']
        t('planer Skopje → Saloniki: w ramce Grecja – „30 w zabudowie (na ulicach z co najmniej 2 pasami w jednym kierunku – 50), 90 poza, 110 …, 130 …”',ok and bool(gr) and gr[0][1]==GRL,(ok,z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/ramka_grecja_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        o=await pg.evaluate("()=>{const t=bdTx('GR','MK');evToast('🏁 Za 2,9 km: Grecja',t,null,20000);const e=$('evT2');return {t,clip:e.scrollHeight>e.clientHeight+1}}")
        await pg.screenshot(path=f'{OUT}/okienko_GR_{VER.split()[-1]}.png')
        t('przypomnienie przed granicą: „'+GRT+'” – nie jest ucięte (320×568)',o['t']==GRT and not o['clip'],o)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (320×568)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
