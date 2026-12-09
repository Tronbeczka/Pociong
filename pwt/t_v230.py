# Wersja 230: mniej połączeń z zewnątrz.
# 1) Overpass: zapytanie najpierw do jednego serwera; następny dopiero po błędzie poprzedniego (od razu) albo gdy ten milczy dłużej niż 4 s
#    (w teście 1,5 s – window.__ovHedge); wygrywa pierwsza poprawna odpowiedź. Dotąd każde zapytanie szło od razu do trzech serwerów.
# 2) Kafelki rzeźby terenu (S3 Mapzen/AWS) nie są pobierane pod zdjęciami lotniczymi (rzeźbę rysujemy tylko na rysowanej mapie).
# 3) Bez zmian (sprawdzane, bo z nich są nazwy miejscowości przy oddaleniu): grubsze kafelki mapy (z≤12) wczytują się także przy zdjęciach.
# APP=/tmp/app/v230.html VER="wersja 230" python3 t_v230.py
import asyncio,sys,os,math,time,json,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v230.html');VER=os.environ.get('VER','wersja 230')
HOSTS=['overpass-api.de','overpass.private.coffee','overpass.kumi.systems']
OV={'mode':['ok','ok','ok'],'log':[]}   # zachowanie serwerów dla zapytań testu: ok | err (503) | remark (200 z uwagą o błędzie) | hang (milczy 30 s)
DEM=[]
async def ovh(route,req):
    q=req.post_data or ''
    q=urllib.parse.parse_qs(q).get('data',[q])[0]
    host=urllib.parse.urlparse(req.url).netloc
    if 'TEST230' not in q:return await route.fallback()   # zwykłe zapytania aplikacji – jak w pozostałych testach
    i=HOSTS.index(host);m=OV['mode'][i];OV['log'].append((host,time.time()))
    try:
        if m=='err':return await route.fulfill(status=503,body='')
        if m=='remark':return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[],'remark':'runtime error: Query timed out'}))
        if m=='hang':await asyncio.sleep(30)
        return await route.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps({'elements':[{'type':'node','id':i+1,'lat':51.1,'lon':17.0}]}))
    except Exception:pass   # zapytanie przerwane przez aplikację
WIDE=[]
async def wideh(route,req):   # grubsze kafelki mapy (z≤12) – liczymy; w wyciągu testowym ich nie ma (404 jak dotąd)
    m=re.search(r'/planet/[^/]+/(\d+)/\d+/\d+\.pbf',req.url)
    if m and int(m.group(1))<=12:WIDE.append(req.url)
    return await route.fallback()
async def demh(route,req):
    DEM.append(req.url)
    return await route.fulfill(status=404,body='')
CALL="""async(a)=>{window.__ovHedge=a[1];window.__ovTo=a[2];const t0=performance.now();
  try{const j=await fetchOverpass('[out:json];/*TEST230-'+a[0]+'*/node(1);out;',a[2],'x|t230-'+a[0]);return {ok:true,id:j.elements[0]&&j.elements[0].id,ms:performance.now()-t0}}
  catch(e){return {ok:false,err:String(e&&e.message||e),ms:performance.now()-t0}}
  finally{delete window.__ovHedge;delete window.__ovTo}}"""
REC="(tag)=>{const o=[...X_LOG.ov].reverse().find(x=>x.tag===tag);return o?Object.keys(o.r).map(i=>({h:o.r[i].h,s:o.r[i].s,on:o.r[i].on})):null}"
async def ovcase(pg,name,modes,hedge=1500,to=8000):
    OV['mode']=modes;OV['log'].clear();t0=time.time()
    r=await pg.evaluate(CALL,[name,hedge,to])
    await pg.wait_for_timeout(300)
    lg=[(h,round(ts-t0,2)) for h,ts in OV['log']];rec=await pg.evaluate(REC,'x|t230-'+name)
    P(name,modes,r,lg,rec)
    return r,lg,rec
async def boot(p,la,lo,orto):
    L={'ortoOn':'true' if orto else 'false','wxMap':'false','terr':'soft'}
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls=L)
    await pg.evaluate("()=>{ortoOn=false}")   # pierwsze wczytanie (bez podstawionego Geoportalu i rzeźby) nie zamawia zdjęć
    await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
    await pg.route(lambda u:'/api/interpreter' in u and any(h in u for h in HOSTS),ovh)
    await pg.route(lambda u:'elevation-tiles-prod' in u,demh)
    await pg.route(lambda u:'tiles.openfreemap.org/planet/' in u,wideh)
    await pg.reload(wait_until='domcontentloaded')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.evaluate("()=>{if(night){night=false;applyNight()}}")
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        # --- A) Overpass po kolei ---
        b,pg,logs=await boot(p,la,lo,False)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r,lg,rec=await ovcase(pg,'1',['ok','ok','ok'])
        t('serwer odpowiada: jedno połączenie (dotąd trzy), wynik z pierwszego',r['ok'] and r['id']==1 and [h for h,_ in lg]==HOSTS[:1],(r,lg))
        t('stan danych: pozostałe dwa serwery „nie pytano (odpowiedział wcześniejszy)”',rec and rec[0]['s']=='ok' and all(x['s']=='nie pytano (odpowiedział wcześniejszy)' for x in rec[1:]),rec)
        r,lg,rec=await ovcase(pg,'2',['err','ok','ok'])
        t('pierwszy serwer z błędem 503: od razu drugi (bez czekania), wynik z drugiego',r['ok'] and r['id']==2 and [h for h,_ in lg]==HOSTS[:2] and r['ms']<1200,(r,lg))
        r,lg,rec=await ovcase(pg,'3',['remark','ok','ok'])
        t('pierwszy odpowiada „runtime error” (kod 200): to też błąd – od razu drugi',r['ok'] and r['id']==2 and [h for h,_ in lg]==HOSTS[:2] and r['ms']<1200,(r,lg))
        r,lg,rec=await ovcase(pg,'4',['hang','ok','ok'])
        d=lg[1][1]-lg[0][1] if len(lg)>=2 else None
        t('pierwszy milczy: drugi dopytany po czasie oczekiwania (1,5 s w teście, %s s), wynik z drugiego, trzeci niepytany'%d,r['ok'] and r['id']==2 and [h for h,_ in lg]==HOSTS[:2] and d is not None and 1.2<=d<=2.4,(r,lg))
        t('stan danych po wygranej drugiego: pierwszy „przerwano”, trzeci „nie pytano”',rec and rec[0]['s']=='przerwano (wygrał inny serwer)' and rec[1]['s']=='ok' and rec[2]['s']=='nie pytano (odpowiedział wcześniejszy)',rec)
        r,lg,rec=await ovcase(pg,'5',['err','err','err'])
        t('wszystkie z błędem: odrzucenie od razu (po trzech próbach)',(not r['ok']) and [h for h,_ in lg]==HOSTS and r['ms']<1500,(r,lg))
        r,lg,rec=await ovcase(pg,'6',['hang','hang','hang'],hedge=1500,to=2500)
        t('wszystkie milczą: odrzucenie po czasie zapytania (2,5 s), trzeci niepytany',(not r['ok']) and [h for h,_ in lg]==HOSTS[:2] and 2.3<=r['ms']/1000<=3.6 and rec and rec[2]['s']=='nie pytano (koniec czasu)',(r,lg,rec))
        # w trakcie zapytania: okno stanu danych pokazuje serwer zapasowy jako niepytany (nie „czeka na odpowiedź”)
        OV['mode']=['hang','ok','ok'];OV['log'].clear()
        await pg.evaluate("()=>{window.__ovHedge=5000;window.__p230=fetchOverpass('[out:json];/*TEST230-7*/node(1);out;',8000,'x|t230-7').catch(()=>null)}")
        await pg.wait_for_timeout(700)
        txt=await pg.evaluate("()=>{const p=X_LOG.probe;X_LOG.probe=X_LOG.probe||'—';try{return xWhy().join('\\n')}finally{X_LOG.probe=p}}")
        ln=[l for l in txt.split('\n') if l.startswith('• Overpass')]
        P('okno:',ln)
        t('okno stanu danych w trakcie: pierwszy „czeka na odpowiedź”, pozostałe „zapasowy”',ln and 'overpass-api.de – czeka na odpowiedź' in ln[0] and ln[0].count('zapasowy (pytany, gdy poprzedni zawiedzie)')==2,ln)
        await pg.evaluate("()=>window.__p230");await pg.evaluate("()=>{delete window.__ovHedge}")
        # zwykłe zapytania aplikacji (przejazdy, pasy, ograniczenia) nadal działają – liczba zapytań do serwerów w czasie jazdy po mieście
        STATS['ovp']=0
        n0=await pg.evaluate("()=>X_LOG.ov.length")
        la2,lo2,hd2,_=roadpos(51.1135,17.0300,('primary','secondary','tertiary'),False)
        await goto(pg,la2,lo2,hd=hd2,speed=10,zoom=1.0,tilt=0,wait=2500)
        recs=await pg.evaluate("()=>X_LOG.ov.filter(x=>!/t230/.test(x.tag)).slice(-8).map(o=>Object.keys(o.r).map(i=>o.r[i].s))")
        P('zapytania aplikacji:',STATS['ovp'],recs[-4:])
        t('zapytania aplikacji: po jednym serwerze na zapytanie (pozostałe „nie pytano”)',all(sum(1 for s in r if s not in ('nie pytano (odpowiedział wcześniejszy)',None))<=1 for r in recs) and any(r[0]=='ok' for r in recs),recs)
        t('brak błędów strony (Overpass)',not [l for l in logs if 'pageerror' in l],logs[:5])
        # --- B) rzeźba terenu na rysowanej mapie: kafelki wysokości są pobierane ---
        await pg.wait_for_timeout(4500)
        nv=len(DEM);P('rzeźba – rysowana mapa:',nv,DEM[:2])
        t('rysowana mapa: kafelki rzeźby terenu pobierane (%d)'%nv,nv>0,nv)
        await b.close()
        # --- C) zdjęcia lotnicze: bez kafelków rzeźby; grubsze kafelki mapy (nazwy miejscowości) – tak ---
        DEM.clear()
        b,pg,logs=await boot(p,la,lo,True)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await G.waitHR(pg,40)
        await pg.wait_for_timeout(6500)
        st=await pg.evaluate("()=>({on:ortoOn,full:ortoFull,show:ortoShow,mos:!!demSt.mos})");P('zdjęcia:',st,len(DEM))
        t('zdjęcia lotnicze: kafelków rzeźby terenu nie pobieramy (%d)'%len(DEM),st['full'] and len(DEM)==0 and not st['mos'],(st,DEM[:3]))
        await cam(pg,.05,0);await pg.wait_for_timeout(3000);await settle(pg,1500)   # ok. 0,14 px/m (tło z grubszych kafelków poniżej 0,3 px/m)
        w=await pg.evaluate("()=>({s:scaleCur,full:ortoFull})");P('oddalenie:',w,len(WIDE),WIDE[:2])
        t('zdjęcia, oddalenie: grubsze kafelki mapy zamawiane jak dotąd (z nich nazwy miejscowości)',len(WIDE)>0 and w['full'] and w['s']<.3,(w,len(WIDE)))
        # wyłączenie zdjęć: rzeźba wraca
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange?e.onchange():e.dispatchEvent(new Event('change'))}")
        await cam(pg,1.0,0);await pg.wait_for_timeout(5000)
        st=await pg.evaluate("()=>({on:ortoOn,full:ortoFull})");P('po wyłączeniu zdjęć:',st,len(DEM))
        t('po wyłączeniu zdjęć: kafelki rzeźby znów pobierane',(not st['on']) and len(DEM)>0,(st,len(DEM)))
        t('brak błędów strony (zdjęcia)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
