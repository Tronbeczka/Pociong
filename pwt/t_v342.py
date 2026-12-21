# Wersja 342: „gdzie jest najbliższa pizzeria?”, „najbliższy bankomat”, „restauracja”, „kawa” – najbliższy wynik wyszukiwarki wokół auta, podpowiedź z „Prowadź”
import asyncio,sys,os,json,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v342.html');VER=os.environ.get('VER','wersja 342')
Q=[]
async def photon(route):
    u=route.request.url;q=urllib.parse.parse_qs(urllib.parse.urlparse(u).query).get('q',[''])[0];Q.append(q)
    F=[]
    if q=='pizzeria':
        F=[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0385,51.1079+2000/111195]},'properties':{'name':'Pizzeria Daleka','city':'Wrocław'}},
           {'type':'Feature','geometry':{'type':'Point','coordinates':[17.0385,51.1079+400/111195]},'properties':{'name':'Pizzeria Roma','street':'Kuźnicza','city':'Wrocław'}}]
    elif q=='kawiarnia':
        F=[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0385,51.1079-700/111195]},'properties':{'name':'Kawiarnia Nero','city':'Wrocław'}}]
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':F}))
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent)}:null"
async def ask(pg,txt,ms=8000):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp,q=await ask(pg,'gdzie jest najbliższa pizzeria')
        t('„gdzie jest najbliższa pizzeria”: najbliższy wynik – „Najbliżej: Pizzeria Roma, 400 metrów stąd.”',sp==['Najbliżej: Pizzeria Roma, 400 metrów stąd.'],sp)
        t('… podpowiedź z „Prowadź”',q and q['t1']=='Pizzeria Roma' and q['b']==['Prowadź'] and q['t2']=='Kuźnicza, Wrocław · 400 m stąd',q)
        sp,q=await ask(pg,'kawa')
        t('„kawa” – szukanie „kawiarnia”: „Najbliżej: Kawiarnia Nero, 700 metrów stąd.”',sp==['Najbliżej: Kawiarnia Nero, 700 metrów stąd.'] and 'kawiarnia' in Q,(sp,Q))
        sp,q=await ask(pg,'najbliższy bankomat')
        t('brak wyników: „Nie znaleziono w pobliżu: bankomat.”',sp==['Nie znaleziono w pobliżu: bankomat.'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
