# Wersja 458: dopracowanie wyglądu – „trasa na mapie” z planera: górny pasek o przejazdach na tej trasie (po powrocie – jak przed);
# odstęp ikony w „Pokaż trasę na mapie”; Samochód: kłódka modelu z odstępem, lakiery zablokowane z ikoną kłódki, polskie nazwy lakierów
# dla czytnika i aria-pressed; Osiągnięcia: ikony zamiast emoji ✅ / 🔒
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v458.html');VER=os.environ.get('VER','wersja 458')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.45,.7].map((f,i)=>{const a=at(f);return {type:'node',id:9500+i,lat:a[0],lon:a[1],tags:i===2?{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9501?25:700),late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}]}}"""
BAN="()=>[$('big').textContent,$('sub').textContent,bannerLv]"
GAP="""(sel)=>{const ic=document.querySelector(sel);if(!ic)return null;const r=ic.getBoundingClientRect();let n=ic.nextSibling;while(n&&n.nodeType===3&&!n.textContent.trim())n=n.nextSibling;if(!n)return null;
  let q;if(n.nodeType===3){const R=document.createRange();R.setStart(n,0);R.setEnd(n,1);q=R.getBoundingClientRect()}else q=n.getBoundingClientRect();return Math.round((q.left-r.right)*10)/10}"""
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
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===3&&$('rxList').querySelectorAll('.tw').length===1")
        g=await pg.evaluate(GAP,'#pkMap svg.ic')
        t('„Pokaż trasę na mapie” – odstęp ikona–napis (dotąd 0 px)',g is not None and g>=6,g)
        b0=await pg.evaluate(BAN)
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1500)
        b1=await pg.evaluate(BAN)
        t('trasa na mapie: u góry „3 przejazdy na trasie”, „bez zapór: 1 · możliwy pociąg przy 1 przejeździe”',ok and b1==['3 przejazdy na trasie','bez zapór: 1 · możliwy pociąg przy 1 przejeździe','ok'],(ok,b0,b1))
        await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(600)
        b2=await pg.evaluate(BAN)
        t('… także po kolejnym odczycie GPS (przed autem bez przejazdu)',b2==b1,b2)
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(500)
        b3=await pg.evaluate(BAN)
        t('„Wróć do planera” – pasek znów zwykły (bez opisu trasy na mapie)',b3[0]!=b1[0] and b3[0] in (b0[0],b2[0]) or (b3[0]!=b1[0] and await pg.evaluate("()=>!window._pmBan")),(b0,b3))
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{openSettings();setCat('car')}");await pg.wait_for_timeout(500)
        g=await pg.evaluate(GAP,'#settings #cars .lk svg.ic')
        t('Samochód: kłódka zablokowanego modelu z odstępem od napisu',g is not None and g>=2,g)
        sw=await pg.evaluate("()=>[...$('carCols').querySelectorAll('button')].map(d=>({l:d.getAttribute('aria-label'),p:d.getAttribute('aria-pressed'),ic:!!d.querySelector('svg.ic'),tx:d.textContent,clk:d.classList.contains('clk')}))")
        t('lakiery: polskie nazwy dla czytnika (dotąd „blue”, „pink”…)',len(sw)>=10 and sw[0]['l']=='Kolor fabryczny modelu' and any(x['l']=='Niebieski' for x in sw) and not any(x['l'] in ('blue','pink','default') for x in sw),[x['l'] for x in sw])
        t('lakiery: wybrany oznaczony (aria-pressed), pozostałe nie',sum(1 for x in sw if x['p']=='true')==1 and sw[0]['p']=='true',[x['p'] for x in sw])
        lk=[x for x in sw if x['clk']]
        t('lakiery zablokowane: kłódka jako ikona (bez emoji), „– zablokowany” dla czytnika',len(lk)>=1 and all(x['ic'] and '🔒' not in x['tx'] and x['l'].endswith('– zablokowany') for x in lk) and not any('🔒' in x['tx'] for x in sw),lk[:2])
        await pg.evaluate("()=>{setCat('');$('achOpen').click()}");await pg.wait_for_timeout(600)
        ac=await pg.evaluate("()=>[...document.querySelectorAll('.achItem .tx b')].map(b=>({t:b.textContent,ic:!!b.querySelector('.ast svg.ic'),ok:!!b.querySelector('.ast.ok')}))")
        t('Osiągnięcia: ikona kłódki / znaczka przy nazwie, bez emoji ✅ / 🔒',len(ac)>=3 and all(x['ic'] for x in ac) and not any(('🔒' in x['t']) or ('✅' in x['t']) for x in ac),ac[:3])
        await pg.screenshot(path='/tmp/pwt/out/v458_ach.png')
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
