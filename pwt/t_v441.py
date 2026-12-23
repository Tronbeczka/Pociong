# Wersja 441: historia przejazdów – podróż z położeniem celu: dotknięcie (albo Enter) – podgląd celu z „Prowadź”; stare wpisy – bez zmian;
# zakończona podróż zapisuje położenie celu
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v441.html');VER=os.environ.get('VER','wersja 441')
now=int(time.time()*1000)
H=[{'t':now-86400000,'to':'Kąty Wrocławskie, Rynek','km':25.9,'min':23,'est':21,'x':0,'xw':0,'lat':51.03,'lon':16.77},{'t':now-2*86400000,'to':'Rynek','km':2.1,'min':8,'est':7}]
ITEMS="()=>[...$('histbox').querySelectorAll('.it')].map(d=>[d.querySelector('b').textContent,d.className,d.getAttribute('role'),d.tabIndex])"
BR="()=>({box:$('histbox').style.display,br:!!window.browse,it:window.browseIt?[window.browseIt.title,+window.browseIt.lat,+window.browseIt.lon]:null})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps(H)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>$('hist').click()");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ITEMS)
        t('podróż z położeniem celu – przycisk (strzałka), stara – bez zmian',r==[['Kąty Wrocławskie, Rynek','it go','button',0],['Rynek','it',None,-1]],r)
        await pg.click('#histbox .it.go');await pg.wait_for_timeout(700);s=await pg.evaluate(BR)
        t('dotknięcie – historia zamknięta, podgląd celu (nazwa, położenie)',s['box']=='none' and s['br'] and s['it']==['Kąty Wrocławskie, Rynek',51.03,16.77],s)
        await pg.evaluate("()=>{try{$('brwBack').click()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.evaluate("()=>$('hist').click()");await pg.wait_for_timeout(300)
        await pg.focus('#histbox .it.go');await pg.keyboard.press('Enter');await pg.wait_for_timeout(700);s=await pg.evaluate(BR)
        t('Enter na podróży – to samo',s['box']=='none' and s['br'] and s['it'] and s['it'][0]=='Kąty Wrocławskie, Rynek',s)
        await pg.evaluate("()=>{try{$('brwBack').click()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{F.to.el.value='Testowy cel';startTrip({lat:51.1,lon:17.03},{lat:51.0456789,lon:16.9123456},{distance:12000,duration:900});trip.t0=Date.now()-600000;finishTrip();$('histbox').style.display='none'}")
        h=await pg.evaluate("()=>JSON.parse(localStorage.getItem('hist'))[0]")
        t('zakończona podróż – położenie celu zapisane (5 miejsc po przecinku)',h['to']=='Testowy cel' and h['lat']==51.04568 and h['lon']==16.91235,h)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
