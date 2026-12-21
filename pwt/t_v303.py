# Wersja 303: przystanki głosem – „dodaj przystanek Sobótka”, „pomiń przystanek” (nowa trasa, „Wróć do przystanku”), bez trasy i bez serwera tras
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v303.html');VER=os.environ.get('VER','wersja 303')
PT={'lat':51.03,'lon':16.9}
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'geometry':{'coordinates':[PT['lon'],PT['lat']]},'properties':{'name':'Sobótka','city':'Sobótka'}}]}))
async def ask(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def idle(pg):
    for _ in range(60):
        if await pg.evaluate("()=>!rerouting"):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await ask(pg,'dodaj przystanek Sobótka')
        t('bez trasy: „Najpierw wyznacz trasę – przystanek dopiszę do niej.”',sp==['Najpierw wyznacz trasę – przystanek dopiszę do niej.'],sp)
        sp=await ask(pg,'pomiń przystanek')
        t('bez trasy: „Nie ma wyznaczonej trasy.”',sp==['Nie ma wyznaczonej trasy.'],sp)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,3);await pg.wait_for_timeout(500)   # 3 m/s – bez szacowania pozycji po kilku sekundach bez odczytów („Brak sygnału GPS” zasłoniłby podpowiedź)
        sp=await ask(pg,'pomiń przystanek')
        t('trasa bez przystanków: „Na trasie nie ma przystanku do pominięcia.”',sp==['Na trasie nie ma przystanku do pominięcia.'],sp)
        q=await pg.evaluate("()=>routeAt(route,(route.along||0)+6000)");PT['lat'],PT['lon']=q[0],q[1]
        sid0=await pg.evaluate("()=>route.sid")
        sp=await ask(pg,'dodaj przystanek Sobótka',1200);await idle(pg);await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>({v:viaList.map(v=>v.label),sid:route.sid})")
        sp2=await pg.evaluate("()=>window.__sp.slice()")
        t('„dodaj przystanek Sobótka”: „Dodaję przystanek: Sobótka”, nowa trasa przez przystanek',sp2[:1]==['Dodaję przystanek: Sobótka'] and r['v']==['Sobótka'] and r['sid']!=sid0,(sp2,r))
        t('… potwierdzenie „Dodano przystanek: Sobótka”',any(x.startswith('Dodano przystanek: Sobótka') for x in sp2),sp2)
        sid1=r['sid']
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await ask(pg,'pomiń najbliższy przystanek',300);await idle(pg);await pg.wait_for_timeout(400)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        r=await pg.evaluate("()=>({v:viaList.map(v=>v.label),sid:route.sid,t1:$('evT1').textContent,b:[...$('evB').children].map(x=>x.textContent),vis:$('evToast').style.display})")
        t('„pomiń najbliższy przystanek”: „Pomijam przystanek: Sobótka. Prowadzę dalej do celu.”, nowa trasa bez niego',sp[:1]==['Pomijam przystanek: Sobótka. Prowadzę dalej do celu.'] and r['v']==[] and r['sid']!=sid1,(sp,r))
        t('… podpowiedź „Pominięto przystanek” z „Wróć do przystanku”',r['vis']=='block' and r['t1']=='Pominięto przystanek' and r['b']==['Wróć do przystanku','OK'],r)
        await pg.evaluate("()=>[...$('evB').children][0].click()");await idle(pg);await pg.wait_for_timeout(400)
        t('„Wróć do przystanku” – przystanek znowu na trasie',await pg.evaluate("()=>viaList.map(v=>v.label)")==['Sobótka'])
        # serwer tras niedostępny – przystanek wraca na listę
        await pg.evaluate("()=>{window.__fr=fetchRoute;fetchRoute=()=>Promise.reject(new Error('brak sieci'));$('evToast').style.display='none'}")
        await ask(pg,'pomiń przystanek',300);await idle(pg);await pg.wait_for_timeout(300)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        r=await pg.evaluate("()=>({v:viaList.map(v=>v.label),t1:$('evT1').textContent})")
        await pg.evaluate("()=>{fetchRoute=window.__fr}")
        t('bez serwera tras: przystanek zostaje, „Nie mogę pominąć przystanku. Prowadzę dalej jak dotąd.”',r['v']==['Sobótka'] and r['t1']=='Nie mogę pominąć przystanku' and sp==['Nie mogę pominąć przystanku. Prowadzę dalej jak dotąd.'],(r,sp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
