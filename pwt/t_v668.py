# Wersja 668: „W pobliżu” i „Po drodze” z włączonym „Ukryj zamknięte” – pod listą „Ukryto N zamkniętych miejsc” (odmiana), liczba schowanych w tej kategorii;
# wyłączone – bez napisu; wszystkie zamknięte (pusta lista z komunikatem) – bez napisu
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v668.html');VER=os.environ.get('VER','wersja 668')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
HID="()=>{const w=document.querySelector('#srchAlong .ls small.hid');return w?w.textContent:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def openS(pg):
    await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(350)
async def chip(pg,k):
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(150)
async def tog(pg):
    await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(200)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T22:00')
        C='Mo-Sa 08:00-20:00'
        L=[['pharm','O1',300,'24/7']]+[['pharm','Z'+str(i),400+i*100,C] for i in range(5)]+[['fuel','F1',500,C],['fuel','F2',700,'24/7'],['charge','C1',600,C],['charge','C2',800,C]]
        await pg.evaluate(NB,L)
        await openS(pg);await chip(pg,'pharm');h0=await pg.evaluate(HID)
        await tog(pg);h1=await pg.evaluate(HID)
        t('apteki: wyłączone – bez napisu; włączone – „Ukryto 5 zamkniętych miejsc”',h0 is None and h1=='Ukryto 5 zamkniętych miejsc',(h0,h1))
        if h1 is None:
            await b.close();t.end();return
        await chip(pg,'fuel');h2=await pg.evaluate(HID)
        t('stacje: „Ukryto 1 zamknięte miejsce”',h2=='Ukryto 1 zamknięte miejsce',h2)
        await chip(pg,'charge');h3=await pg.evaluate(HID);w=await pg.evaluate("()=>(document.querySelector('#srchAlong .ls small.wait')||{}).textContent||null")
        t('ładowarki – wszystkie zamknięte: komunikat, bez napisu o ukrytych',h3 is None and w and w.startswith('Brak czynnych teraz'),(h3,w))
        await pg.evaluate(NB,[['pharm','O1',300,'24/7'],['pharm','Z1',400,C],['pharm','Z2',500,C],['pharm','Z3',600,C]])
        await openS(pg);await chip(pg,'pharm');h4=await pg.evaluate(HID)
        t('„Ukryto 3 zamknięte miejsca”',h4=='Ukryto 3 zamknięte miejsca',h4)
        await tog(pg);await pg.evaluate("()=>{$('srchX').click()}")
        # „Po drodze”
        await at(pg,'2027-01-11T12:00')
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel');
          poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja 6 km',oh:'Mo-Su 06:00-22:00'},mk(A+6000,30)));
          poi.push(Object.assign({id:'f3',kind:'fuel',name:'Stacja 12 km',oh:'Mo-Su 06:00-22:00'},mk(A+12000,30)));
          poi.push(Object.assign({id:'f4',kind:'fuel',name:'Stacja 15 km',oh:'Mo-Su 06:00-22:00'},mk(A+15000,30)))}""")
        await at(pg,'2027-01-11T21:50')
        await openS(pg);await tog(pg);await chip(pg,'fuel');h5=await pg.evaluate(HID)
        r=await pg.evaluate("()=>[...document.querySelectorAll('#srchAlong .ls>div .t b')].map(b=>b.textContent)")
        t('„Po drodze”: dwie zamknięte w chwili dojazdu – „Ukryto 2 zamknięte miejsca”, widać tylko stację 6 km',h5=='Ukryto 2 zamknięte miejsca' and r==['Stacja 6 km'],(h5,r))
        await tog(pg)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
