# Wersja 623: planer z trasami alternatywnymi – znaczek „Omija strefę” przy trasie, która nie wjeżdża do strefy czystego transportu,
# gdy inna proponowana trasa do niej wjeżdża; bez znaczka, gdy wszystkie trasy wjeżdżają, gdy żadna nie wjeżdża i przy wyłączonych strefach
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v623.html');VER=os.environ.get('VER','wersja 623')
OUT='/tmp/shots/v623';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0985)
RA=[(A[0],A[1]+(B[1]-A[1])*k/40) for k in range(41)]   # prosto na wschód (przez strefę)
RB=[A]+[(A[0]+(51.125-A[0])*k/10,A[1]+.004*k/10) for k in range(1,11)]+[(51.125,A[1]+.004+(B[1]-A[1]-.008)*k/30) for k in range(1,31)]+[(51.125+(A[0]-51.125)*k/10,B[1]-.004+.004*k/10) for k in range(1,11)]   # łukiem od północy
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
def rt(R,v):
    co=[[b,a] for a,b in R];d=L(R)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Testowa','distance':d,'duration':d/v},{'maneuver':{'type':'arrive','location':co[-1]},'name':'','distance':0,'duration':0}]
    return {'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/v,'legs':[{'steps':st}]}
async def osrm(route,request):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':[rt(RA,10),rt(RB,12)]}))
def zone(la,lo,dy,dx):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':{'name':'Strefa Czystego Transportu','start_date':'2024-01-01'},'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
CARDS="""()=>[...document.querySelectorAll('#altlist .alt')].map(b=>{const g=b.querySelector('.tg.sct'),r=b.getBoundingClientRect(),q=g&&g.getBoundingClientRect();
  return {sct:g?g.textContent:null,zone:!!b.querySelector('.rcz'),in:g?(q.left>=r.left&&q.right<=r.right+.5&&q.width>40):null,ic:g?!!g.querySelector('svg.ic'):null}})"""
CON="""()=>{const k=document.querySelector('#altlist .tg.sct');if(!k)return null;const c=getComputedStyle(k).color,bg=getComputedStyle(k).backgroundColor;
  const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return {c,bg,r:Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate(INJ,[zone(A[0],17.0685,.004,.006)])   # strefa na trasie prostej, z dala od łuku
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:'Cel testowy',sub:'Wrocław',label:'Cel testowy, Wrocław',lat:a[0],lon:a[1]}],'to');$('sug').firstChild.click()}",list(B))
        ok=False
        for _ in range(80):
            if await pg.evaluate("()=>!!(planRoute.alts&&planRoute.alts.length===2&&document.querySelectorAll('#altlist .alt').length===2&&document.querySelector('#altlist .rcz'))"):ok=True;break
            await pg.wait_for_timeout(250)
        t('planer: dwie trasy, jedna przez strefę',ok)
        c=await pg.evaluate(CARDS)
        t('trasa łukiem (bez strefy): znaczek „Omija strefę” z liściem; trasa prosto – wiersz o strefie, bez znaczka',
          len(c)==2 and c[0]['zone'] and c[0]['sct'] is None and (not c[1]['zone']) and c[1]['sct']=='Omija strefę' and c[1]['ic'] and c[1]['in'],c)
        k=await pg.evaluate(CON)
        t('znaczek czytelny (kontrast ≥ 4,5)',k is not None and k['r']>=4.5,k)
        await pg.screenshot(path=f'{OUT}/alts_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight();renderAlts()}");await pg.wait_for_timeout(400)
        k=await pg.evaluate(CON)
        t('noc: znaczek czytelny (kontrast ≥ 4,5)',k is not None and k['r']>=4.5,k)
        await pg.screenshot(path=f'{OUT}/alts_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}")
        await pg.evaluate(INJ,[zone(51.116,17.0685,.012,.006)]);await pg.evaluate("()=>{renderAlts()}");await pg.wait_for_timeout(300)   # obie trasy przez strefę
        c=await pg.evaluate(CARDS)
        t('obie trasy przez strefę – bez znaczka',len(c)==2 and c[0]['zone'] and c[1]['zone'] and c[0]['sct'] is None and c[1]['sct'] is None,c)
        await pg.evaluate(INJ,[zone(51.30,17.0685,.004,.006)]);await pg.evaluate("()=>{renderAlts()}");await pg.wait_for_timeout(300)   # żadna
        c=await pg.evaluate(CARDS)
        t('żadna trasa nie wjeżdża – bez znaczka',len(c)==2 and not c[0]['zone'] and not c[1]['zone'] and c[0]['sct'] is None and c[1]['sct'] is None,c)
        await pg.evaluate(INJ,[zone(A[0],17.0685,.004,.006)])
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'));renderAlts()}");await pg.wait_for_timeout(300)
        c=await pg.evaluate(CARDS)
        t('strefy wyłączone w ustawieniach – bez znaczka i wiersza',len(c)==2 and all(x['sct'] is None and not x['zone'] for x in c),c)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
