# Wersja 627: podgląd miejsca z godzinami otwarcia nad „Prowadź tutaj”: wynik wyszukiwarki (Photon) z numerem obiektu OSM – jedno zapytanie
# Overpass „node(…)/way(…)”, pigułka „Otwarte do 20:00” (zielona) / „Zamknięte – otwarcie jutro o 08:00” (czerwona); ulica (bez numeru obiektu)
# – bez zapytania i bez pigułki; miejsce z listy „W pobliżu” – od razu; pigułka nie nachodzi na przyciski, znika po wyjściu z podglądu; noc – czytelna
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v627.html');VER=os.environ.get('VER','wersja 627')
OUT='/tmp/shots/v627';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
FEAT=[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.032,51.110]},'properties':{'name':'Apteka Testowa','street':'Rynek','housenumber':'1','city':'Wrocław','osm_type':'N','osm_id':4242,'osm_key':'amenity','osm_value':'pharmacy'}},
      {'type':'Feature','geometry':{'type':'Point','coordinates':[17.040,51.105]},'properties':{'name':'Sklep Testowy','city':'Wrocław','osm_type':'W','osm_id':777,'osm_key':'shop','osm_value':'supermarket'}},
      {'type':'Feature','geometry':{'type':'Point','coordinates':[17.045,51.100]},'properties':{'name':'Ulica Testowa','city':'Wrocław','osm_type':'W','osm_id':888,'osm_key':'highway','osm_value':'residential'}}]
Q=[]
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'type':'FeatureCollection','features':FEAT}))
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        Q.append(m.group(1)+m.group(2))
        oh={'node4242':'Mo-Fr 08:00-20:00; Sa 09:00-14:00','way777':'Mo-Sa 06:00-22:00; Su 10:00-18:00'}.get(m.group(1)+m.group(2))
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':{'opening_hours':oh} if oh else {}}]}))
    await route.fallback()
PILL="""()=>{const e=$('brwOh');if(!e)return null;const r=e.getBoundingClientRect(),g=$('brwGo').getBoundingClientRect();return {d:getComputedStyle(e).display,t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,ic:!!e.querySelector('svg'),
  gap:Math.round(g.top-r.bottom),cx:Math.round((r.left+r.right)/2),l:Math.round(r.left),rr:Math.round(r.right),W:innerWidth}}"""
CON="""()=>{const k=$('brwOh');const c=getComputedStyle(k).color,bg=getComputedStyle(k).backgroundColor;
  const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def search(pg,q,i):
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
    await pg.fill('#srchIn',q);
    for _ in range(40):
        n=await pg.evaluate("()=>[...document.querySelectorAll('#srchSug>div')].filter(d=>typeof d.onclick==='function').length")
        if n>=3:break
        await pg.wait_for_timeout(200)
    await pg.evaluate("(i)=>{[...document.querySelectorAll('#srchSug>div')].filter(d=>typeof d.onclick==='function')[i].click()}",i)
async def pill(pg,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(PILL)
        if r and r['d']!='none':return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(PILL)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/**',photon),('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T10:00')
        await search(pg,'apteka testowa',0)
        r=await pill(pg)
        t('apteka z wyszukiwarki: zapytanie „node(4242)” i pigułka „Otwarte do 20:00” (zielona, z zegarem)',Q==['node4242'] and r and r['d']=='flex' and r['t']=='Otwarte do 20:00' and r['c']=='on' and r['ic'],(Q,r))
        if not r:   # (poprzednia wersja – bez pigułki; dalsze kroki nie mają sensu)
            await b.close();t.end();return
        await pg.wait_for_timeout(700)
        r=await pg.evaluate(PILL)
        t('pigułka nad „Prowadź tutaj”, bez nachodzenia, na środku i w ekranie',r['gap']>=4 and abs(r['cx']-r['W']/2)<=2 and r['l']>=0 and r['rr']<=r['W'],r)
        k=await pg.evaluate(CON);t('dzień: czytelna (kontrast ≥ 4,5)',k>=4.5,k)
        await pg.screenshot(path=f'{OUT}/pill_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate(PILL)
        t('po „Wróć do mojej pozycji” pigułka znika',r['d']=='none',r)
        # sklep (way) wieczorem – zamknięty
        await at(pg,'2027-01-11T22:30')
        await search(pg,'sklep testowy',1)
        r=await pill(pg)
        t('sklep (way 777) o 22:30: „Zamknięte – otwarcie jutro o 06:00” (czerwona)',Q[-1:]==['way777'] and r['t']=='Zamknięte – otwarcie jutro o 06:00' and r['c']=='off',(Q,r))
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k=await pg.evaluate(CON);t('noc: czytelna (kontrast ≥ 4,5)',k>=4.5,k)
        await pg.screenshot(path=f'{OUT}/pill_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight();$('brwBack').click()}");await pg.wait_for_timeout(500)
        # ulica – bez zapytania i bez pigułki
        n0=len(Q)
        await search(pg,'ulica testowa',2)
        await pg.wait_for_timeout(1500)
        r=await pg.evaluate(PILL)
        t('ulica (bez numeru obiektu usługi) – bez zapytania i bez pigułki',len(Q)==n0 and r['d']=='none',(Q,r))
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(500)
        # ponownie apteka – z pamięci (bez drugiego zapytania)
        await at(pg,'2027-01-11T10:00')
        await search(pg,'apteka testowa',0)
        r=await pill(pg)
        t('ta sama apteka drugi raz – bez nowego zapytania',Q.count('node4242')==1 and r['t']=='Otwarte do 20:00',(Q,r))
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(500)
        # miejsce z godzinami z listy – od razu
        await pg.evaluate("()=>{enterBrowse({title:'Stacja z listy',sub:'',label:'Stacja z listy',lat:51.11,lon:17.04,oh:'24/7'})}")
        r=await pill(pg,1000)
        t('miejsce z listy (godziny znane) – „Otwarte całą dobę” od razu',r['t']=='Otwarte całą dobę' and r['c']=='on',r)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
