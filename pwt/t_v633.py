# Wersja 633: w czasie jazdy – cel otwarty teraz, ale zamknięty, gdy dojedziemy: jeden komunikat na trasę („Cel może być zamknięty, gdy dojedziemy”,
# „Otwarte do 20:00, przyjazd ok. 20:0x (godziny z OpenStreetMap).”) i krótki komunikat głosowy; bez komunikatu, gdy zdążymy, gdy cel jest już
# zamknięty, przy samym celu i przy celu bez godzin
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v633.html');VER=os.environ.get('VER','wersja 633')
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
TOAST="()=>({v:$('evToast').style.display==='block',t1:$('evT1').textContent,t2:$('evT2').textContent.replace(/\\u00a0/g,' ')})"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def start(pg,oh):
    await pg.evaluate("(a)=>{F.to.pt={lat:a[0],lon:a[1],label:'Sklep'};if(a[2])F.to.pt.oh=a[2];F.to.el.value='Sklep';$('pick').style.display='flex';$('go').click()}",[B[0],B[1],oh])
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):return True
        await pg.wait_for_timeout(250)
    return False
POS={'km':0.0}
async def drive(pg,km):   # jazda krokami po 50 m (odczyt co 1 s czasu testu – bez „skoków” odrzucanych przez filtr GPS)
    await pg.evaluate("()=>{if(route)route.ohChk=0;$('evToast').style.display='none'}")
    x=POS['km']
    while True:
        x=min(km,x+.05)
        await fix(pg,A[0],A[1]+x*1000/KX,90,12);await pg.wait_for_timeout(60)
        if x>=km:break
    POS['km']=km
    await pg.wait_for_timeout(500)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}")
        await at(pg,'2027-01-11T19:20')
        ok=await start(pg,'Mo-Su 08:00-20:00')
        t('jazda do celu z godzinami otwarcia',ok)
        await drive(pg,1)
        q=await pg.evaluate(TOAST);s=await pg.evaluate("()=>!!route.ohSaid")
        t('o 19:20 (przyjazd ok. 19:46) – bez komunikatu',not s and 'zamknięty' not in q['t1'],(s,q))
        await at(pg,'2027-01-11T19:40')
        await drive(pg,1.2)
        q=await pg.evaluate(TOAST)
        t('o 19:40 (przyjazd po 20:00): „Cel może być zamknięty, gdy dojedziemy” – „Otwarte do 20:00, przyjazd ok. 20:0x (godziny z OpenStreetMap).”',
          q['v'] and q['t1'].endswith('Cel może być zamknięty, gdy dojedziemy') and re.match(r'^Otwarte do 20:00, przyjazd ok\. 20:0\d \(godziny z OpenStreetMap\)\.$',q['t2']) is not None,q)
        sd=await pg.evaluate("()=>window.__said.filter(x=>/Cel może być zamknięty/.test(x))")
        t('głosem raz: „Cel może być zamknięty, gdy dojedziemy.”',sd==['Cel może być zamknięty, gdy dojedziemy.'],sd)
        await drive(pg,1.5);await drive(pg,1.8)
        q=await pg.evaluate(TOAST);sd=await pg.evaluate("()=>window.__said.filter(x=>/Cel może być zamknięty/.test(x))")
        t('jeden komunikat na trasę',not ('zamknięty' in q['t1'] and q['v']) and len(sd)==1,(q,sd))
        # cel już zamknięty (teraz i przy przyjeździe) – bez komunikatu (o tym mówi planer)
        await pg.evaluate("()=>{route.ohSaid=0;if(typeof ohArrive==='function')ohArrive.k=null}");await at(pg,'2027-01-11T20:30')
        await drive(pg,2)
        q=await pg.evaluate(TOAST)
        t('cel zamknięty już teraz – bez komunikatu',not await pg.evaluate("()=>!!route.ohSaid") and not (q['v'] and 'zamknięty' in q['t1']),q)
        # przy samym celu – bez komunikatu (położenie na trasie ustawione wprost – bez 18 km jazdy)
        await at(pg,'2027-01-11T19:59')
        await pg.evaluate("()=>{route.ohSaid=0;if(typeof ohArrive==='function')ohArrive.k=null;route.ohChk=0;route.along=route.len-150;typeof ohArrive==='function'&&ohArrive()}");await pg.wait_for_timeout(400)
        t('przy samym celu (< 300 m) – bez komunikatu',not await pg.evaluate("()=>!!route.ohSaid"))
        await pg.evaluate("()=>{route.ohSaid=0;if(typeof ohArrive==='function')ohArrive.k=null;route.ohChk=0;route.along=route.len-2000;typeof ohArrive==='function'&&ohArrive()}");await pg.wait_for_timeout(400)
        t('(kontrola: 2 km przed celem o 19:59 – komunikat jest)',await pg.evaluate("()=>!!route.ohSaid"))
        # cel bez godzin – bez komunikatu i bez zapytań
        await pg.evaluate("()=>{clearRoute()}");await pg.wait_for_timeout(300)
        await at(pg,'2027-01-11T19:40')
        ok=await start(pg,None)
        POS['km']=0.0;await drive(pg,1)
        t('cel bez godzin – bez komunikatu',ok and not await pg.evaluate("()=>!!route.ohSaid"))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
