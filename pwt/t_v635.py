# Wersja 635: dotknięcie ikonki stacji / ładowarki / parkingu przy celu na mapie w czasie jazdy – komunikat z nazwą, odległością po trasie,
# złączami, godzinami otwarcia w chwili dojazdu; „Dodaj przystanek” (stacja) / „Prowadź” (parking); dotknięcie obok – bez komunikatu
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v635.html');VER=os.environ.get('VER','wersja 635')
OUT='/tmp/shots/v635';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
TOAST="()=>({v:$('evToast').style.display==='block',t1:$('evT1').textContent,t2:$('evT2').textContent.replace(/\\u00a0/g,' '),b:[...$('evB').querySelectorAll('button')].map(x=>x.textContent)})"
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend)"):break
            await pg.wait_for_timeout(500)
        for _ in range(40):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='parking'&&x.kind!=='charge');
          poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja Testowa',oh:'Mo-Su 06:00-22:00'},mk(A+200,-30)));
          clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}""")
        it=None
        for _ in range(20):
            await pg.wait_for_timeout(250)
            it=await pg.evaluate("()=>{const L=(drawSignsAll.po||[]).filter(x=>x.o&&x.o.name==='Stacja Testowa');return L.length?{x:L[0].x,y:L[0].y}:null}")
            if it:break
        t('ikonka stacji 200 m przed autem na mapie (miejsce do dotknięcia)',it is not None,it)
        if not it or not await pg.evaluate("()=>typeof poiTap==='function'"):   # (poprzednia wersja – bez dotykania ikonek)
            t('dotknięcie ikonki obsługiwane',False);await b.close();t.end();return
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        ob=await pg.evaluate("(a)=>{for(const [dx,dy] of [[-110,140],[-90,200],[-60,260],[-130,90]]){const x=a[0]+dx,y=a[1]+dy,e=document.elementFromPoint(x,y);if(e&&e.id==='vmap')return [x,y]}return null}",[it['x'],it['y']])
        if ob:
            await pg.mouse.click(ob[0],ob[1]);await pg.wait_for_timeout(400)
        q=await pg.evaluate(TOAST)
        t('dotknięcie mapy obok ikonki – bez komunikatu o stacji',ob is not None and not (q['v'] and 'Stacja Testowa' in q['t1']),(ob,q))
        it=await pg.evaluate("()=>{const L=(drawSignsAll.po||[]).filter(x=>x.o&&x.o.name==='Stacja Testowa');return L.length?{x:L[0].x,y:L[0].y}:null}")
        await pg.mouse.click(it['x'],it['y']);await pg.wait_for_timeout(400)
        q=await pg.evaluate(TOAST)
        t('dotknięcie ikonki (w południe): „Stacja Testowa”, „za 200 m · otwarte do 22:00”, „Dodaj przystanek”, „OK”',
          q['v'] and q['t1'].endswith('Stacja Testowa') and re.match(r'^za (19|20|21)0 m · otwarte do 22:00$',q['t2']) is not None and q['b']==['Dodaj przystanek','OK'],q)
        await pg.screenshot(path=f'{OUT}/tap_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{window.__st=null;const o=pdAddStop;pdAddStop=(x,nm)=>{window.__st=nm};try{[...$('evB').querySelectorAll('button')][0].click()}finally{pdAddStop=o}}")
        t('„Dodaj przystanek” – stacja jako przystanek',await pg.evaluate("()=>window.__st")=='Stacja Testowa')
        # stan w chwili dojazdu: stacja 2 km dalej o 21:58 (dojazd ok. 22:01) – „zamknięte, gdy dojedziemy …” (ikonka podana wprost, bez czekania na klatkę)
        q=await pg.evaluate("""()=>{const R=route,a=routeAt(R,(R.along||0)+2000);const o={id:'f2',kind:'fuel',name:'Stacja Daleka',oh:'Mo-Su 06:00-22:00',lat:a[0]-30/111195,lon:a[1]};poi.push(o);
          clkOff=(new Date('2027-01-11T21:58').getTime()-Date.now())/1000;$('evToast').style.display='none';
          drawSignsAll.po=[{x:150,y:300,u:8,kind:'fuel',o}];const r=poiTap(150,300);
          return {r,v:$('evToast').style.display==='block',t1:$('evT1').textContent,t2:$('evT2').textContent.replace(/\\u00a0/g,' ')}}""")
        t('stacja 2 km dalej o 21:58 (dojazd po 22:00): „za 2,0 km · zamknięte, gdy dojedziemy – otwarcie jutro o 06:00”',q['r'] and q['v'] and q['t2']=='za 2,0 km · zamknięte, gdy dojedziemy – otwarcie jutro o 06:00',q)
        await pg.evaluate("()=>{poi=poi.filter(x=>x.name!=='Stacja Daleka');clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}")
        # ładowarka z opisem złączy (w południe – otwarta)
        await pg.evaluate("""()=>{const R=route,a=routeAt(R,(R.along||0)+110);poi=poi.filter(x=>x.name!=='Stacja Testowa');
          poi.push({id:'c1',kind:'charge',name:'Ładowarka Testowa',ev:'CCS · do 150 kW',oh:'24/7',lat:a[0]-35/111195,lon:a[1]});
          clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000;$('evToast').style.display='none'}""")
        it=None
        for _ in range(20):
            await pg.wait_for_timeout(250)
            it=await pg.evaluate("()=>{const L=(drawSignsAll.po||[]).filter(x=>x.o&&x.o.name==='Ładowarka Testowa');return L.length?{x:L[0].x,y:L[0].y}:null}")
            if it:break
        if it:
            await pg.mouse.click(it['x'],it['y']);await pg.wait_for_timeout(400)
        q=await pg.evaluate(TOAST)
        t('ładowarka: „za 110 m · CCS · do 150 kW · otwarte całą dobę”',it is not None and q['v'] and q['t1'].endswith('Ładowarka Testowa') and re.match(r'^za (10|11|12)0 m · CCS · do 150 kW · otwarte całą dobę$',q['t2']) is not None,(it,q))
        # parking przy celu – „Prowadź”
        await pg.evaluate("""()=>{const R=route,a=routeAt(R,(R.along||0)+130);poi=poi.filter(x=>x.name!=='Ładowarka Testowa');
          endPt={lat:a[0],lon:a[1]+400/(111195*Math.cos(rad(a[0]))),label:'Cel'};poi.push({id:'p1',kind:'parking',name:'Parking Testowy',fee:'no',lat:a[0]-35/111195,lon:a[1]});$('evToast').style.display='none'}""")
        it=None
        for _ in range(20):
            await pg.wait_for_timeout(250)
            it=await pg.evaluate("()=>{const L=(drawSignsAll.po||[]).filter(x=>x.o&&x.o.name==='Parking Testowy');return L.length?{x:L[0].x,y:L[0].y}:null}")
            if it:break
        if it:
            await pg.mouse.click(it['x'],it['y']);await pg.wait_for_timeout(400)
        q=await pg.evaluate(TOAST)
        t('parking przy celu: „… m od celu · bezpłatny”, przyciski „Prowadź” i „OK”',it is not None and q['v'] and q['t1'].endswith('Parking Testowy') and ' m od celu · bezpłatny' in q['t2'] and q['b']==['Prowadź','OK'],(it,q))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
