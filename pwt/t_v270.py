# Wersja 270: „Udostępnij → Przejazd” – współrzędne i adresy z udostępnionych linków i tekstów
import asyncio,sys,os,json
from urllib.parse import quote
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v270.html');VER=os.environ.get('VER','wersja 270')
CASES=[
 # (opis, title, text, url, oczekiwany punkt albo None, oczekiwana nazwa, oczekiwane zapytanie)
 ('Mapy Google – miejsce (dokładne !3d!4d, nie środek widoku @)','Hala Stulecia','', 'https://www.google.com/maps/place/Hala+Stulecia/@51.1069,17.0773,17z/data=!3m1!4b1!4m6!3m5!1s0x0:0x0!8m2!3d51.10694!4d17.07733',(51.10694,17.07733),'Hala Stulecia',''),
 ('Mapy Google – tekst z nazwą, adresem i krótkim linkiem','','Hala Stulecia\nWystawowa 1, 51-618 Wrocław\nhttps://maps.app.goo.gl/AbCdEf',None,None,'Hala Stulecia','Hala Stulecia, Wystawowa 1, 51-618 Wrocław'),
 ('Mapy Google – link ?q=','','https://maps.google.com/?q=51.0999,17.0322',None,(51.0999,17.0322),'Udostępnione miejsce',''),
 ('Mapy Google – api=1&destination=','','Jedź tu: https://www.google.com/maps/dir/?api=1&destination=51.11,17.06',None,(51.11,17.06),'Jedź tu',''),
 ('geo: z nazwą','','geo:0,0?q=51.0999,17.0322(Rynek)',None,(51.0999,17.0322),'Rynek',''),
 ('geo:','','geo:51.12,17.04',None,(51.12,17.04),'Udostępnione miejsce',''),
 ('Waze ll=','','Jedź ze mną: https://waze.com/ul?ll=51.10,17.03&navigate=yes',None,(51.10,17.03),'Jedź ze mną',''),
 ('Waze to=ll.','','https://www.waze.com/live-map/directions?to=ll.51.1043%2C17.0312',None,(51.1043,17.0312),'Udostępnione miejsce',''),
 ('Mapy Apple','Dworzec','', 'https://maps.apple.com/?address=Pi%C5%82sudskiego&ll=51.0985,17.0368&q=Dworzec',(51.0985,17.0368),'Dworzec',''),
 ('OpenStreetMap ze znacznikiem','','https://www.openstreetmap.org/?mlat=51.1100&mlon=17.0300#map=17/51.1/17.0',None,(51.11,17.03),'Udostępnione miejsce',''),
 ('OpenStreetMap – widok','','https://www.openstreetmap.org/#map=17/51.10950/17.03210',None,(51.1095,17.0321),'Udostępnione miejsce',''),
 ('same liczby w zdaniu','','Spotkanie tutaj: 51.1079, 17.0385',None,(51.1079,17.0385),'Spotkanie tutaj',''),
 ('adres z numerem domu i kodem – bez fałszywych współrzędnych','','ul. Legnicka 58/12, 54-204 Wrocław',None,None,'ul. Legnicka 58/12, 54-204 Wrocław','ul. Legnicka 58/12, 54-204 Wrocław'),
 ('sam krótki link','','https://maps.app.goo.gl/XyZ',None,None,'Udostępnione miejsce',''),
 ('poza zakresem','','geo:95.0,17.0',None,None,'Udostępnione miejsce',''),
]
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        bad=[]
        for d,ti,tx,ur,pt,lab,q in CASES:
            r=await pg.evaluate("(a)=>shareParse(a[0],a[1],a[2])",[ti,tx,ur or ''])
            gp=(round(r['pt']['lat'],5),round(r['pt']['lon'],5)) if r['pt'] else None
            if gp!=(tuple(round(x,5) for x in pt) if pt else None) or r['label']!=lab or r['q']!=q:bad.append((d,r))
        t('rozpoznawanie: Google, geo:, Waze, Apple, OSM, same liczby; adres bez fałszywych współrzędnych',not bad,bad)
        # 1) link z współrzędnymi – podgląd miejsca
        u='https://www.google.com/maps/place/Hala+Stulecia/@51.1069,17.0773,17z/data=!3m1!4b1!4m6!3m5!1s0x0:0x0!8m2!3d51.10694!4d17.07733'
        await pg.goto(ORIGIN+'?title='+quote('Hala Stulecia')+'&url='+quote(u,safe=''),wait_until='load');await ready(pg)
        await pg.wait_for_timeout(2600)
        q=await pg.evaluate("()=>({b:!!window.browse,it:window.browseIt&&{t:window.browseIt.title,lat:window.browseIt.lat,lon:window.browseIt.lon},go:getComputedStyle($('brwGo')).display,s:location.search})")
        t('link z Map Google: podgląd miejsca „Hala Stulecia” z „Prowadź tutaj”; adres strony bez parametrów',q['b'] and q['it']=={'t':'Hala Stulecia','lat':51.10694,'lon':17.07733} and q['go']!='none' and q['s']=='',q)
        # 2) tekst z adresem – wyszukiwarka
        await pg.goto(ORIGIN+'?text='+quote('Hala Stulecia\nWystawowa 1, 51-618 Wrocław\nhttps://maps.app.goo.gl/AbCdEf',safe=''),wait_until='load');await ready(pg)
        await pg.wait_for_timeout(2200)
        q=await pg.evaluate("()=>({box:$('srchBox').style.display,v:$('srchIn').value,b:!!window.browse})")
        t('tekst z adresem: wyszukiwarka z „Hala Stulecia, Wystawowa 1, 51-618 Wrocław”',q['box']=='block' and q['v']=='Hala Stulecia, Wystawowa 1, 51-618 Wrocław' and not q['b'],q)
        # 3) sam krótki link – komunikat; zapisana trasa do wznowienia – bez pytania „Wznowić trasę?”
        await pg.evaluate("()=>localStorage.setItem('resume',JSON.stringify({t:Date.now(),to:{lat:51.03,lon:16.77,label:'Test'},via:[]}))")
        await pg.goto(ORIGIN+'?text='+quote('https://maps.app.goo.gl/XyZ',safe=''),wait_until='load');await ready(pg)
        seen=set()
        for _ in range(13):
            await pg.wait_for_timeout(1000)
            x=await pg.evaluate("()=>$('evToast').style.display==='block'?$('evT1').textContent:null")
            if x:seen.add(x)
        t('sam krótki link: „Nie rozpoznano miejsca”; bez pytania o wznowienie trasy','Nie rozpoznano miejsca' in seen and 'Wznowić trasę?' not in seen,seen)   # (bywa też jednorazowa podpowiedź o znaku przejazdu)
        await b.close()
    t.end()
asyncio.run(main())
