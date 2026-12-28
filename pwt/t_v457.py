# Wersja 457: tablica przejazdu w czasie jazdy – z „Przed nami” i po dotknięciu przejazdu na mapie: „Będziesz tu ok. HH:MM (według trasy)”, przy
# możliwym czekaniu ten sam pociąg co na liście „Przed nami” (wyróżniony); przejazd już minięty – bez zdania; w planerze dotknięcie na mapie – jak
# z „Listy przejazdów”; poprawki: tablica pociągu otwarta po tablicy przejazdu nie wraca po 10 s do tablicy przejazdu; w widoku całej trasy
# przejazdy na trasie da się dotknąć, a nienarysowanych pociągów – nie
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v457.html');VER=os.environ.get('VER','wersja 457')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const X=window.__xy;   // przejazdy w stałych miejscach na trasie (wybranych z pierwszej wyznaczonej trasy) – trasa po „Jedź” liczona od nowa
  return {elements:X?[0,1].map(i=>({type:'node',id:9900+i,lat:X[i][0],lon:X[i][1],tags:{railway:'level_crossing','crossing:barrier':'full'}})):[],full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9900?20:600),late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null},{t:eta+2400,late:0,name:'KD 66100 → Legnica',live:false,along:null,sp:null}]}}"""
BOARD="""()=>{const B=$('xBoard'),l=B.querySelector('.xme'),h=B.querySelector('h3');return {open:getComputedStyle(B).display!=='none',h3:h?h.textContent:null,line:l?l.textContent:null,
  hit:!!l&&l.classList.contains('hit'),me:[...B.querySelectorAll('.xr.me')].map(r=>r.textContent)}}"""
TAP="(id)=>{const c=xAll.get(id),q=proj(c.lat,c.lon);if(!q)throw new Error('przejazd '+id+' poza kadrem');window.mapTap(q.x,q.y)}"
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
def near(a,b):return a is not None and b is not None and abs((mins(a)-mins(b)+720)%1440-720)<=1
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok0=await until(pg,"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>{window.__xy=[routeAt(route,route.len*.25),routeAt(route,route.len*.6)];$('pickx').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2&&$('rxList').querySelectorAll('.tw').length===1")
        r0=await pg.evaluate("()=>{const b=$('rxList').querySelector('.rxr');return {xt:b.querySelector('.xt').textContent,tw:b.querySelector('.tw').textContent.replace('możliwy pociąg ok. ','')}}")
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(2000)   # trasa na mapie (oddalona) – przejazdy jako kropki
        await pg.evaluate(TAP,9900);await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        import re as _re
        mm=_re.fullmatch(r'Będziesz tu ok\. (\d\d:\d\d) \(według trasy\) – możliwy pociąg ok\. (\d\d:\d\d)',bd['line'] or '')
        mn=lambda x:int(x[:2])*60+int(x[3:5])
        # (od 618) godzina na tablicy liczona chwilę później niż na liście – na granicy minuty bywa o minutę późniejsza
        t('planer, trasa na mapie: dotknięcie kropki przejazdu – tablica jak z „Listy przejazdów”',ok0 and ok and bool(mm) and (mn(mm.group(1))-mn(r0['xt']))%1440 in (0,1) and mm.group(2)==r0['tw'] and bd['hit'],(ok0,ok,r0,bd))
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(600)
        await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}")
        for _ in range(4):await pg.wait_for_timeout(700);await fix(pg,51.1079,17.0385,30,0)
        ok=await until(pg,"()=>!!route&&!!nav&&!window.planPend&&$('pick').style.display==='none'",15000)
        await pg.evaluate("()=>stepListOpen()");await pg.wait_for_timeout(400)
        sl=await pg.evaluate("""()=>{const r=[...$('stepList').querySelectorAll('.slL > .x')];return r.map(x=>{const s=x.querySelectorAll('.slT small');return {k:s[0]?s[0].textContent:'',w:x.querySelector('.slW')?x.querySelector('.slW').textContent:''}})}""")
        await pg.evaluate("()=>{$('stepList').querySelector('.slL > .x').click()}");await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        m=re.fullmatch(r'Będziesz tu ok\. (\d\d:\d\d) \(według trasy\) – możliwe czekanie, pociąg ok\. (\d\d:\d\d)',bd['line'] or '')
        e1=re.search(r'ok\. (\d\d:\d\d)$',sl[0]['k']) if sl else None;w1=re.search(r'pociąg ok\. (\d\d:\d\d)$',sl[0]['w']) if sl else None
        t('jazda: z „Przed nami” – „Będziesz tu ok. … – możliwe czekanie, pociąg ok. …” (te same godziny co na liście), wyróżnione',
          ok and bool(m) and bool(e1) and bool(w1) and near(m.group(1),e1.group(1)) and near(m.group(2),w1.group(1)) and bd['hit'],(ok,sl,bd))
        t('… na liście pociągów wyróżniony ten pociąg (IC 6101), inne nie',len(bd['me'])==1 and 'IC 6101' in bd['me'][0],bd['me'])
        await pg.wait_for_timeout(10800)
        bd2=await pg.evaluate(BOARD)
        t('… po odświeżeniu tablicy (10 s) – zdanie zostaje',bd2['line'] is not None and bd2['line'].startswith('Będziesz tu ok. ') and bd2['hit'],bd2)
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        await pg.evaluate("()=>routeOverview()");await pg.wait_for_timeout(2200)   # widok całej trasy – przejazdy na ekranie (w 3D za autem bywają poza kadrem)
        await pg.evaluate(TAP,9901);await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        e2=await pg.evaluate("()=>{const c=xAll.get(9901),f=slXInfo(c,routeCross(c).along);return f.eta.replace('ok. ','')}")
        m=re.fullmatch(r'Będziesz tu ok\. (\d\d:\d\d) \(według trasy\)',bd['line'] or '')
        t('jazda: dotknięcie przejazdu na mapie (bez pociągu w tym czasie) – samo „Będziesz tu ok. …”',bd['open'] and bool(m) and near(m.group(1),e2) and not bd['hit'] and bd['me']==[],(bd,e2))
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        tr=await pg.evaluate("""()=>{const R=route,p=routeAt(R,R.len*.5),t={id:'TEST 1 → Nigdzie',lat:p[0]+.004,lon:p[1]+.004,heading:0,speed:40};trains.push(t);
          const q=proj(t.lat,t.lon);let r=null;if(q){window.mapTap(q.x,q.y);const h=$('xBoard').querySelector('h3');r={open:getComputedStyle($('xBoard')).display!=='none',h3:h?h.textContent:''}}
          trains.splice(trains.indexOf(t),1);$('xBoard').style.display='none';return r}""")
        t('widok całej trasy: pociąg (po oddaleniu nienarysowany) – dotknięcie nie otwiera jego tablicy',tr is not None and not (tr['open'] and tr['h3'].startswith('TEST')),tr)
        await pg.evaluate("()=>{const c=xAll.get(9900);route.along=routeCross(c).along+200}")
        await pg.evaluate(TAP,9900);await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        t('przejazd już minięty – tablica bez zdania „Będziesz tu”',bd['open'] and bd['line'] is None,bd)
        await pg.evaluate("()=>{const c=xAll.get(9901);showBoard(c,{R:route,al:routeCross(c).along,sl:1})}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>showTrainBoard({id:'IC 6101 → Kraków Główny',lat:51.1,lon:17.0,speed:50,late:0})");await pg.wait_for_timeout(10800)
        bd=await pg.evaluate(BOARD)
        t('tablica pociągu po tablicy przejazdu – po 10 s nadal tablica pociągu (dotąd wracała tablica przejazdu)',bd['open'] and (bd['h3'] or '').startswith('IC 6101') and bd['line'] is None,bd)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
