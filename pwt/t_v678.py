# Wersja 678: planer z dwiema trasami – szybszą dojedziemy przed zamknięciem celu, wolniejszą po nim: przy wolniejszej znaczek „Cel zamknięty”;
# obie zdążą, obie po zamknięciu albo szybsza przed otwarciem – bez znaczka; czytelny w dzień i w nocy
import asyncio,sys,os,json,math,re,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v678.html');VER=os.environ.get('VER','wersja 678')
OUT='/tmp/shots/v678';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0985)
RA=[(A[0],A[1]+(B[1]-A[1])*k/40) for k in range(41)]
RB=[A]+[(A[0]+(51.125-A[0])*k/10,A[1]+.004*k/10) for k in range(1,11)]+[(51.125,A[1]+.004+(B[1]-A[1]-.008)*k/30) for k in range(1,31)]+[(51.125+(A[0]-51.125)*k/10,B[1]-.004+.004*k/10) for k in range(1,11)]
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
def rt(R,v):
    co=[[b,a] for a,b in R];d=L(R)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Testowa','distance':d,'duration':d/v},{'maneuver':{'type':'arrive','location':co[-1]},'name':'','distance':0,'duration':0}]
    return {'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/v,'legs':[{'steps':st}]}
async def osrm(route,request):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':[rt(RA,10),rt(RB,10)]}))
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if re.search(r'\bnode\(4242\);out tags;',q):
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':4242,'tags':{'amenity':'bank','name':'Bank','opening_hours':'Mo-Su 08:00-20:00'}}]}))
    await route.fallback()
CARDS="()=>[...document.querySelectorAll('#altlist .alt')].map(b=>{const g=b.querySelector('.tg.shut');return {sh:g?g.textContent:null,dur:+b.querySelector('.arr').dataset.dur}})"
CON="""()=>{const k=document.querySelector('#altlist .tg.shut');if(!k)return null;const c=getComputedStyle(k).color,bg=getComputedStyle(k).backgroundColor;
  const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def cards(pg,want,ms=5000):
    for _ in range(ms//200):
        c=await pg.evaluate(CARDS)
        if want(c):return c
        await pg.wait_for_timeout(200)
    return await pg.evaluate(CARDS)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm),('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        d=[L(RA)/10,L(RB)/10]
        # wyjazd tak, by szybsza zdążyła (przyjazd ok. 1 min przed 20:00), a wolniejsza nie
        import datetime
        dep=datetime.datetime(2027,1,11,20,0,0)-datetime.timedelta(seconds=d[0]+60)
        await at(pg,dep.strftime('%Y-%m-%dT%H:%M:%S'))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:'Bank',sub:'Wrocław',label:'Bank, Wrocław',lat:a[0],lon:a[1],osm:'N4242'}],'to');$('sug').firstChild.click()}",list(B))
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(planRoute.alts&&planRoute.alts.length===2&&document.querySelectorAll('#altlist .alt').length===2)"):ok=True;break
            await pg.wait_for_timeout(250)
        c=await cards(pg,lambda c:any(x['sh'] for x in c))
        t(f'dwie trasy (ok. {round(d[0]/60)} i {round(d[1]/60)} min): przy wolniejszej (po 20:00) „Cel zamknięty”, przy szybszej – nie',ok and len(c)==2 and c[0]['sh'] is None and c[1]['sh']=='Cel zamknięty',(ok,c,d))
        if not (len(c)==2 and c[1]['sh']):
            await b.close();t.end();return
        k1=await pg.evaluate(CON)
        await pg.screenshot(path=f'{OUT}/cards_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(200);k2=await pg.evaluate(CON)
        await pg.screenshot(path=f'{OUT}/cards_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(200)
        t('czytelny znaczek (kontrast ≥ 4,5) w dzień i w nocy',k1 and k2 and k1>=4.5 and k2>=4.5,(k1,k2))
        await at(pg,'2027-01-11T19:00');await pg.evaluate("()=>{renderAlts()}")
        c=await cards(pg,lambda c:True,600);await pg.wait_for_timeout(600);c=await pg.evaluate(CARDS)
        t('o 19:00 obie zdążą – bez znaczka',all(x['sh'] is None for x in c),c)
        dep=datetime.datetime(2027,1,12,8,0,0)-datetime.timedelta(seconds=d[0]+60)
        await at(pg,dep.strftime('%Y-%m-%dT%H:%M:%S'));await pg.evaluate("()=>{renderAlts()}");await pg.wait_for_timeout(800);c=await pg.evaluate(CARDS)
        t('rano szybszą przed otwarciem (8:00), wolniejszą już po – bez znaczka (wystarczy chwilę poczekać)',all(x['sh'] is None for x in c),c)
        await at(pg,'2027-01-11T20:30');await pg.evaluate("()=>{renderAlts()}");await pg.wait_for_timeout(800);c=await pg.evaluate(CARDS)
        n=await pg.evaluate("()=>$('ohinfo').textContent")
        t('o 20:30 obie po zamknięciu – bez znaczków (mówi o tym napis „Cel: …”)',all(x['sh'] is None for x in c) and 'zamknięte' in n,(c,n))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
