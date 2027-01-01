# Wersja 727: lista „Przed nami” – przy „Wjedź na prom” czas rejsu: trasa Gdańsk → Gdynia → prom → Karlskrona → Kalmar (emulator OSRM z t_v718) –
# „Gdynia – Karlskrona · rejs ok. 10 h 30 min”; rejs podzielony na dwa kroki promowe (20000 s + 17800 s) – też „rejs ok. 10 h 30 min” (suma), w jednym
# wierszu; „Zjedź z promu” bez czasu rejsu; krótki rejs (30 s) – bez dopisku; trasa bez promu – bez „rejs”
import asyncio,sys,os,json,math,copy
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v727.html');VER=os.environ.get('VER','wersja 727')
OUT='/tmp/shots/v727';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v718.py').read();i=src.index('\nasync def main(');F={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v718.html');VER=os.environ.get('VER','wersja 718')","APP=None;VER=None"),'t718','exec'),F)
M={'m':''}
def build2():
    j=copy.deepcopy(F['build']()[0]);st=j['routes'][0]['legs'][0]['steps']
    k=[n for n,x in enumerate(st) if x['mode']=='ferry']
    if k and M['m']=='split':
        x=st[k[0]];y=copy.deepcopy(x);d=x['distance']
        x['distance']=d*0.55;x['duration']=20000
        y.update(distance=d*0.45,duration=17800,name='Bałtyk');y['maneuver']={'type':'new name','modifier':'straight','location':[F['FR'][3][1],F['FR'][3][0]]}
        st.insert(k[0]+1,y)
    if k and M['m']=='short':
        st[k[0]]['duration']=30
        j['routes'][0]['duration']-=F['FD']-30
    return j
async def osrm2(rt,req):
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps(build2()))
RD="""()=>{stepListOpen();const R=[...document.querySelectorAll('#stepList .slL>div')].map(x=>[(x.querySelector('.slT b')||{}).textContent,[...x.querySelectorAll('.slT small')].map(s=>s.textContent)]);stepListClose();return R}"""
RST="()=>{try{clearRoute()}catch(e){}planRoute.r=null;$('rinfo').textContent=''}"   # kolejny plan na tej samej stronie – bez starej trasy (F['plan'] czeka na „Trasa” w opisie)
async def go(pg,BE):
    await pg.evaluate("(p)=>{F.to.pt={lat:p[0],lon:p[1],label:'Cel testowy'};F.to.el.value='Cel testowy';$('pick').style.display='flex';$('go').click()}",list(BE))
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>500&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        A0=F['A'][0];BE=F['B'][-1]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A0[0],lon=A0[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm2)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        ok=await F['plan'](pg,A0,BE);st=await go(pg,BE)
        r=await pg.evaluate(RD)
        fe=[x for x in r if str(x[0]).startswith('Wjedź na prom')];fo=[x for x in r if str(x[0]).startswith('Zjedź z promu')]
        t('„Przed nami”: „Wjedź na prom” – „Gdynia – Karlskrona · rejs ok. 10 h 30 min”',ok and st and len(fe)==1 and fe[0][1]==['Gdynia – Karlskrona · rejs ok. 10 h 30 min'],(ok,st,r))
        if not (fe and fe[0][1] and 'rejs' in fe[0][1][-1]):
            await b.close();t.end();return
        t('„Zjedź z promu” i pozostałe wiersze – bez czasu rejsu',len(fo)==1 and not any('rejs' in s for x in r if x is not fe[0] for s in x[1]),r)
        await pg.evaluate("()=>stepListOpen()");await pg.wait_for_timeout(300);await pg.screenshot(path=f'{OUT}/przed_nami_prom_{VER.split()[-1]}.png');await pg.evaluate("()=>stepListClose()")
        M['m']='split'
        for _ in range(2):
            await pg.wait_for_timeout(800);await pg.evaluate(RST)
            ok=await F['plan'](pg,A0,BE);st=await go(pg,BE)
            good=False
            for _ in range(20):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.some(s=>s.type==='new name'&&s.fe))"):good=True;break
                await pg.wait_for_timeout(250)
            if good:break
        q=await pg.evaluate("()=>route.steps.map(s=>[s.type,s.fe||0,Math.round(s.dur||0)])")
        r=await pg.evaluate(RD);fe=[x for x in r if str(x[0]).startswith('Wjedź na prom')]
        t('rejs w dwóch krokach promowych (20000 s + 17800 s): „rejs ok. 10 h 30 min” – suma, jeden dopisek',ok and st and len(fe)==1 and fe[0][1]==['Gdynia – Karlskrona · rejs ok. 10 h 30 min']
          and sum(1 for s in r for x in s[1] if 'rejs' in x)==1 and [x[:2] for x in q][:3]==[['depart',0],['ferry',1],['new name',1]],(ok,st,q,r))
        M['m']='short'
        for _ in range(2):   # trasa z bieżącego trybu emulatora (przy obciążeniu spóźniona odpowiedź poprzedniego zapytania bywa wyścigiem) – najwyżej dwa podejścia
            await pg.wait_for_timeout(800);await pg.evaluate(RST)
            ok=await F['plan'](pg,A0,BE);st=await go(pg,BE)
            good=False
            for _ in range(20):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.some(s=>s.type==='ferry'&&Math.round(s.dur)===30))"):good=True;break
                await pg.wait_for_timeout(250)
            if good:break
        r=await pg.evaluate(RD);fe=[x for x in r if str(x[0]).startswith('Wjedź na prom')]
        t('krótki rejs (30 s): bez dopisku o czasie rejsu',ok and st and len(fe)==1 and fe[0][1]==['Gdynia – Karlskrona'],(ok,st,fe))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        M['m']='';F['SC']['fer']=False
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=F['B'][0][0],lon=F['B'][0][1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm2)])
        ok=await F['plan'](pg,F['B'][0],BE);st=await go(pg,BE)
        for _ in range(20):
            r=await pg.evaluate(RD)
            if r:break
            await pg.wait_for_timeout(250)
        t('trasa bez promu (Karlskrona → Kalmar): w „Przed nami” bez „rejs”',ok and st and len(r)>=1 and not any('rejs' in s for x in r for s in x[1]),(ok,st,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (bez promu)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
