# Wersja 273: udostępnione miejsce w trakcie jazdy – „dodać jako przystanek do przerwanej trasy?”
import asyncio,sys,os,json,time
from urllib.parse import quote
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v273.html');VER=os.environ.get('VER','wersja 273')
U='https://www.google.com/maps/place/Hala+Stulecia/@51.1069,17.0773,17z/data=!3m1!4b1!4m6!3m5!1s0x0:0x0!8m2!3d51.10694!4d17.07733'
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def share(pg,resume):
    await pg.evaluate("(r)=>{if(r)localStorage.setItem('resume',JSON.stringify(r));else localStorage.removeItem('resume')}",resume)
    await pg.goto(ORIGIN+'?title='+quote('Hala Stulecia')+'&url='+quote(U,safe=''),wait_until='load');await ready(pg)
    seen=[]
    for _ in range(8):
        await pg.wait_for_timeout(1000)
        x=await pg.evaluate("()=>$('evToast').style.display==='block'?[$('evT1').textContent,$('evT2').textContent,[...$('evB').children].map(b=>b.textContent)]:null")
        if x and x not in seen:seen.append(x)
        if x and x[0].startswith('Trasa do'):break
    return seen
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        now=int(time.time()*1000)
        # bez przerwanej trasy – sam podgląd, bez pytania
        seen=await share(pg,None)
        t('bez przerwanej trasy: podgląd miejsca, bez pytania',await pg.evaluate("()=>!!window.browse") and not [x for x in seen if x[0].startswith('Trasa do')],seen)
        # przerwana trasa starsza niż 4 h – bez pytania
        seen=await share(pg,{'t':now-5*3600*1000,'to':{'lat':51.03,'lon':16.77,'label':'Praca'},'via':[]})
        t('trasa sprzed ponad 4 h: bez pytania',not [x for x in seen if x[0].startswith('Trasa do')],seen)
        # udostępniono sam cel przerwanej trasy – bez pytania
        seen=await share(pg,{'t':now,'to':{'lat':51.10694,'lon':17.07733,'label':'Hala'},'via':[]})
        t('udostępniony cel tej samej trasy: bez pytania',not [x for x in seen if x[0].startswith('Trasa do')],seen)
        # przerwana trasa do pracy – pytanie i „Dodaj przystanek”
        seen=await share(pg,{'t':int(time.time()*1000),'to':{'lat':51.03,'lon':16.77,'label':'Praca'},'via':[]})
        q=[x for x in seen if x[0].startswith('Trasa do')]
        t('przerwana trasa: „Trasa do: Praca – Dodać „Hala Stulecia” jako przystanek po drodze?” [Dodaj przystanek] [Wznów trasę] [Nie]',
          q and q[0]==['Trasa do: Praca','Dodać „Hala Stulecia” jako przystanek po drodze?',['Dodaj przystanek','Wznów trasę','Nie']],seen)
        if q:
            await pg.evaluate("()=>[...$('evB').children][0].click()")
            for _ in range(40):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>1)"):break
                await pg.wait_for_timeout(500)
            r=await pg.evaluate("()=>({r:!!route,b:!!window.browse,via:viaList.map(v=>[+v.lat.toFixed(5),+v.lon.toFixed(5)]),end:endPt&&[+endPt.lat.toFixed(3),+endPt.lon.toFixed(3)]})")
            t('„Dodaj przystanek”: trasa do pracy przez udostępnione miejsce',r['r'] and not r['b'] and r['via']==[[51.10694,17.07733]] and r['end']==[51.03,16.77],r)
        await b.close()
    t.end()
asyncio.run(main())
