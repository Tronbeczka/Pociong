# Wersja 630: „W pobliżu” – także apteki (do 3 km) z godzinami otwarcia i „Prowadź”; zapytanie Overpass obejmuje apteki;
# napisy przy wczytywaniu i przy braku miejsc wymieniają apteki; stacje, ładowarki i parkingi – bez zmian
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v630.html');VER=os.environ.get('VER','wersja 630')
OUT='/tmp/shots/v630';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def el(i,tags,dn):return {'type':'node','id':910000+i,'lat':LA+dn/111195,'lon':LO,'tags':tags}
NB=[el(1,{'amenity':'fuel','name':'Stacja A','opening_hours':'24/7'},300),el(2,{'amenity':'pharmacy','name':'Apteka Dzienna','opening_hours':'Mo-Fr 08:00-20:00; Sa 09:00-14:00'},400),
    el(3,{'amenity':'pharmacy','name':'Apteka Całodobowa','opening_hours':'24/7'},1500),el(4,{'amenity':'pharmacy'},2500),el(5,{'amenity':'parking','name':'Parking P'},500)]
SEEN={'q':''}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:6000' in q and 'charging_station' in q:
        SEEN['q']=q
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':NB if MODE['m']=='full' else []}))
    await route.fallback()
MODE={'m':'full'}
LIST="""()=>[...document.querySelectorAll('#srchAlong .ls>div')].map(r=>{const s=r.querySelector('.t small'),o=s&&s.querySelector('.oh');return {n:r.querySelector('.t b').textContent,s:s?s.textContent.replace(/\\u00a0/g,' '):'',oh:o?o.textContent.replace(/\\u00a0/g,' '):null,c:o?o.className:null,b:r.querySelector('button').textContent}})"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T21:00').getTime()-Date.now())/1000}")
        await pg.evaluate("()=>{$('srchfab').click()}")
        w=''
        for _ in range(10):
            w=await pg.evaluate("()=>{const e=document.querySelector('#srchAlong small.wait');return e?e.textContent:''}")
            if w:break
            await pg.wait_for_timeout(50)
        for _ in range(60):
            if await pg.evaluate("()=>document.querySelectorAll('#srchAlong .ch button').length>0"):break
            await pg.wait_for_timeout(250)
        t('zapytanie obejmuje apteki do 3 km','around:3000' in SEEN['q'] and 'amenity=pharmacy' in SEEN['q'],SEEN['q'][-200:])
        t('napis przy wczytywaniu: „Szukam stacji, ładowarek, parkingów i aptek w pobliżu…” (jeśli zdążył się pokazać)',w in ('','Szukam stacji, ładowarek, parkingów i aptek w pobliżu…'),w)
        ch=await pg.evaluate("()=>[...document.querySelectorAll('#srchAlong .ch button')].map(x=>[x.dataset.k,x.textContent])")
        t('kategorie: Stacje paliw 1, Parkingi 1, Apteki 3 (z ikoną)',ch==[['fuel','Stacje paliw 1'],['parking','Parkingi 1'],['pharm','Apteki 3']],ch)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='pharm');b&&b.click()}");await pg.wait_for_timeout(200)
        L=await pg.evaluate(LIST)
        t('apteki od najbliższej o 21:00: dzienna „zamknięte – otwarcie jutro o 08:00”, całodobowa „otwarte całą dobę”, bez godzin – „Apteka”, „Prowadź”',
          [x['n'] for x in L]==['Apteka Dzienna','Apteka Całodobowa','Apteka'] and L[0]['oh']=='zamknięte – otwarcie jutro o 08:00' and L[0]['c']=='oh off'
          and L[1]['oh']=='otwarte całą dobę' and L[2]['oh'] is None and all(x['b']=='Prowadź' for x in L),L)
        await pg.screenshot(path=f'{OUT}/pharm_{VER.split()[-1]}.png')
        g=await pg.evaluate("()=>{let r=null;const o=nbGo;nbGo=(x,nm)=>{r=nm};try{const e=[...document.querySelectorAll('#srchAlong .ls>div button')][1];e&&e.click()}finally{nbGo=o}return r}")
        t('„Prowadź” przy aptece – prowadzenie do niej',g=='Apteka Całodobowa',g)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='fuel');b&&b.click()}");await pg.wait_for_timeout(200)
        L=await pg.evaluate(LIST)
        t('stacje paliw – bez zmian (bez aptek na liście)',[x['n'] for x in L]==['Stacja A'],L)
        r=await pg.evaluate("()=>pdVoice('parking')")
        t('„najbliższy parking” – parking, nie apteka',r.startswith('Najbliższy parking: Parking P'),r)
        # brak miejsc
        MODE['m']='none';await pg.evaluate("()=>{nbC=null;$('srchX').click()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('srchfab').click()}")
        w2=''
        for _ in range(40):
            w2=await pg.evaluate("()=>{const e=document.querySelector('#srchAlong small.wait');return e?e.textContent:''}")
            if w2.startswith('W pobliżu nie ma'):break
            await pg.wait_for_timeout(250)
        t('brak miejsc: „W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.”',w2=='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.',w2)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
