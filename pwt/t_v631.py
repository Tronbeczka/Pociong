# Wersja 631: ładowarki na listach „W pobliżu” i „Po drodze” – złącza i największa moc z OSM („CCS, Type 2 · do 150 kW”);
# bez tagów złączy – nic; stacje paliw bez zmian; przypadki rozpoznawania (lista mocy „50 kW;100 kW”, „150kW”, przecinek, kVA, „no”)
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v631.html');VER=os.environ.get('VER','wersja 631')
OUT='/tmp/shots/v631';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
def el(i,tags,dn):return {'type':'node','id':920000+i,'lat':A[0]+dn/111195,'lon':A[1],'tags':tags}
NB=[el(1,{'amenity':'charging_station','name':'Szybka','socket:type2_combo':'2','socket:type2_combo:output':'150 kW','socket:type2':'1','socket:type2:output':'22 kW','opening_hours':'24/7'},300),
    el(2,{'amenity':'charging_station','name':'Wolna','socket:type2':'2','socket:type2:output':'22 kW'},600),
    el(3,{'amenity':'charging_station','name':'Bez opisu'},900),el(4,{'amenity':'fuel','name':'Stacja A'},400)]
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:6000' in q and 'charging_station' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':NB}))
    if 'toll_booth' in q:
        a=[A[0]+20/111195,A[1]+(B[1]-A[1])*.3]
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':930001,'lat':a[0],'lon':a[1],'tags':{'amenity':'charging_station','name':'Przy trasie','socket:chademo':'1','socket:chademo:output':'50 kW','socket:type2_combo':'1','socket:type2_combo:output':'50 kW;100 kW'}}]}))
    await route.fallback()
CASES=[[{'socket:type2':'2','socket:type2:output':'22 kW'},'Type 2 · do 22 kW'],
 [{'socket:type2_combo':'2','socket:type2_combo:output':'150 kW','socket:chademo':'1','socket:chademo:output':'50 kW','socket:type2':'1','socket:type2:output':'43 kW'},'CCS, CHAdeMO, Type 2 · do 150 kW'],
 [{'socket:type2':'yes'},'Type 2'],[{'socket:type2':'no','socket:schuko':'1'},'gniazdko 230 V'],
 [{'socket:tesla_supercharger':'8','socket:tesla_supercharger:output':'250 kW'},'Tesla · do 250 kW'],
 [{'socket:type2_combo':'1','socket:type2_combo:output':'50 kW;100 kW'},'CCS · do 100 kW'],[{'socket:type2_combo':'1','socket:type2_combo:output':'7,4 kW'},'CCS · do 7,4 kW'],
 [{'socket:type2_combo':'1','socket:type2_combo:output':'150kW'},'CCS · do 150 kW'],[{'charging_station:output':'11 kW'},'do 11 kW'],[{},''],
 [{'socket:type2':'1','socket:type2:output':'22 kVA'},'Type 2'],[{'socket:type2_combo':'1','socket:tesla_supercharger_ccs':'4'},'CCS']]
LIST="""()=>[...document.querySelectorAll('#srchAlong .ls>div')].map(r=>({n:r.querySelector('.t b').textContent,s:r.querySelector('.t small').textContent}))"""
async def cat(pg,k):
    await pg.evaluate("()=>{$('srchfab').click()}")
    for _ in range(60):
        if await pg.evaluate("()=>document.querySelectorAll('#srchAlong .ch button').length>0"):break
        await pg.wait_for_timeout(250)
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(200)
    return await pg.evaluate(LIST)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        has=await pg.evaluate("()=>typeof evInfo==='function'")
        t('opis ładowarki w aplikacji',has)
        if has:
            r=await pg.evaluate("(C)=>C.map(([t,e])=>{const x=evInfo(t);return x===e?null:[t,x,e]}).filter(Boolean)",CASES)
            t(f'rozpoznawanie złączy i mocy: {len(CASES)} przypadków',r==[],r)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}")
        L=await cat(pg,'charge')
        t('„W pobliżu” – ładowarki: „300 m stąd · CCS, Type 2 · do 150 kW · otwarte całą dobę”, „600 m stąd · Type 2 · do 22 kW”, bez opisu – sama odległość',
          L==[{'n':'Szybka','s':'300 m stąd · CCS, Type 2 · do 150 kW · otwarte całą dobę'},{'n':'Wolna','s':'600 m stąd · Type 2 · do 22 kW'},{'n':'Bez opisu','s':'900 m stąd'}],L)
        await pg.screenshot(path=f'{OUT}/ev_{VER.split()[-1]}.png')
        L=await cat(pg,'fuel')
        t('stacje paliw – bez zmian',L==[{'n':'Stacja A','s':'400 m stąd'}],L)
        await pg.evaluate("()=>{$('srchX').click()}")
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        for _ in range(40):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        L=await cat(pg,'charge')
        t('„Po drodze” – ładowarka przy trasie: „za 6,0 km · CCS, CHAdeMO · do 100 kW”',L==[{'n':'Przy trasie','s':'za 6,0 km · CCS, CHAdeMO · do 100 kW'}],L)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
