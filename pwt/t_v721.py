# Wersja 721: granica przekraczana promem – trasa Gdańsk → Gdynia → prom → Karlskrona → Kalmar (emulator OSRM z t_v718): slBorders – przejście PL → SE
# oznaczone jako promowe, w obrębie rejsu (przy pierwszym punkcie Szwecji, najdalej w porcie); lista „Przed nami” – „Wjazd do Szwecji” · „prom: Polska –
# Szwecja”; w czasie rejsu ok. 3 km wcześniej przypomnienie „Za … : Szwecja” z limitami; trasa lądem przez obwód królewiecki (bez promu) – bez przejścia
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v721.html');VER=os.environ.get('VER','wersja 721')
OUT='/tmp/shots/v721';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v718.py').read();i=src.index('\nasync def main(');F={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v718.html');VER=os.environ.get('VER','wersja 718')","APP=None;VER=None"),'t718','exec'),F)
async def main():
    t=T()
    async with async_playwright() as p:
        A0=F['A'][0];BE=F['B'][-1]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A0[0],lon=A0[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',F['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        ok=await F['plan'](pg,A0,BE)
        await pg.evaluate("(p)=>{F.to.pt={lat:p[0],lon:p[1],label:'Cel testowy'};F.to.el.value='Cel testowy';$('pick').style.display='flex';$('go').click()}",list(BE))
        st=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(route&&route.len>500&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):st=True;break
            await pg.wait_for_timeout(250)
        _,la,lf,lb=F['build']()
        g=await pg.evaluate("()=>slBorders(route).map(x=>[Math.round(x.al),x.from,x.to,x.fe||0])")
        t(f'przejście PL → SE na promie (w obrębie rejsu {round(la/1000)}–{round((la+lf)/1000)} km)',ok and st and len(g)==1 and g[0][1:]==['PL','SE',1] and la<g[0][0]<=la+lf+500,(ok,st,g))
        if not (g and g[0][3]==1):
            await b.close();t.end();return
        r=await pg.evaluate("""()=>{stepListOpen();const R=[...document.querySelectorAll('#stepList .slL>div')].map(x=>[(x.querySelector('.slT b')||{}).textContent,(x.querySelector('.slT small')||{}).textContent]);stepListClose();return R}""")
        gr=[x for x in r if x[0]=='Wjazd do Szwecji']
        t('„Przed nami”: „Wjazd do Szwecji” · „prom: Polska – Szwecja” (po „Wjedź na prom”)',len(gr)==1 and gr[0][1]=='prom: Polska – Szwecja' and any(str(x[0]).startswith('Wjedź na prom') for x in r),r)
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        al=g[0][0]
        q=await pg.evaluate("(d)=>[routeAt(route,d),routeAt(route,d+40)]",al-4000)
        hd=(math.degrees(math.atan2((q[1][1]-q[0][1])*math.cos(math.radians(q[0][0])),q[1][0]-q[0][0]))+360)%360
        for _ in range(8):
            await fix(pg,q[0][0],q[0][1],hd,8);await pg.wait_for_timeout(60)
        for dd in range(al-4000,al-300,40):   # 40 m na odczyt (skok > 70 m/s byłby odrzucony)
            q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
            await fix(pg,q[0],q[1],hd,30);await pg.wait_for_timeout(25)
        await pg.wait_for_timeout(500)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Szwecja'))")
        alc=await pg.evaluate("()=>Math.round(route.along||0)")
        t('na promie ok. 3 km przed granicą: „Za … : Szwecja” · „Limity: 50 w zabudowie, 70 poza, 110 na autostradach.” (raz)',len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 70 poza, 110 na autostradach.',(L,alc,al))
        await pg.screenshot(path=f'{OUT}/prom_granica_{VER.split()[-1]}.png')
        q=await pg.evaluate("""()=>{const co=[[18.646,54.352],[19.40,54.50],[20.51,54.71],[21.30,55.10],[21.14,55.71]];const R=makeRoute(co,20000);R.steps=[{type:'depart',dist:R.len,dur:20000,off:0},{type:'arrive',dist:0,dur:0,off:R.len}];
          return slBorders(R).map(x=>[x.from,x.to,x.fe||0])}""")
        t('trasa lądem Gdańsk → Królewiec → Kłajpeda (bez promu): bez przejścia granicy z pozycją (nieznany kraj między)',q==[],q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
