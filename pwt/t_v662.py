# Wersja 662: planer – przystanek po drodze z godzinami otwarcia: „Przystanek Stacja Testowa: otwarte do 22:00” / „… zamknięte, gdy dojedziemy – otwarcie
# jutro o 06:00” (stan w chwili dojazdu do przystanku, nie do celu); dotknięcie – tydzień z godziną dojazdu; przystanek bez godzin – bez napisu
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
from ohdlg import DLG,rows
APP=os.environ.get('APP','/tmp/app/v662.html');VER=os.environ.get('VER','wersja 662')
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));V=(51.1079,17.0385+6000/KX);B=(51.1079,17.0385+20000/KX)
def seg(P,Q,n):return [(P[0],P[1]+(Q[1]-P[1])*k/n) for k in range(n+1)]
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
async def osrm(route,req):
    r1=seg(A,V,24);r2=seg(V,B,56);co=[[b,a] for a,b in r1+r2[1:]];d1=L(r1);d2=L(r2)
    leg=lambda P,Q,d:{'steps':[{'maneuver':{'type':'depart','location':[P[1],P[0]]},'name':'Testowa','distance':d,'duration':d/12},{'maneuver':{'type':'arrive','location':[Q[1],Q[0]]},'name':'','distance':0,'duration':0}],'distance':d,'duration':d/12}
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':[{'geometry':{'type':'LineString','coordinates':co},'distance':d1+d2,'duration':(d1+d2)/12,'legs':[leg(A,V,d1),leg(V,B,d2)]}]}))
VIA="()=>[...document.querySelectorAll('#ohvia>div')].map(d=>({t:d.textContent.replace(/\\u00a0/g,' '),c:d.className,role:d.getAttribute('role')}))"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def via(pg,f,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(VIA)
        if f(r):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(VIA)
async def plan2(pg,v):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(v)=>{F.via.pt=v;F.via.el.value=v.label||'Punkt'}",v)
    await pg.evaluate("(it)=>{showSug([it],'to');$('sug').firstChild.click()}",{'title':'Cel','sub':'','label':'Cel testowy','lat':B[0],'lon':B[1]})
    for _ in range(80):
        if await pg.evaluate("()=>!!(planRoute.r&&route&&route.len>19000&&viaList.length===1&&document.querySelector('#altlist .alt'))"):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T21:40')
        ok=await plan2(pg,{'lat':V[0],'lon':V[1],'label':'Stacja Testowa, Wrocław','oh':'Mo-Su 06:00-22:00'})
        r=await via(pg,lambda r:len(r)>0)
        t('21:40 (dojazd do przystanku ok. 21:48): „Przystanek Stacja Testowa: otwarte do 22:00” – zielony, przycisk',ok and r==[{'t':'Przystanek Stacja Testowa: otwarte do 22:00','c':'on','role':'button'}],(ok,r))
        if not r:
            await b.close();t.end();return
        n=await pg.evaluate("()=>$('ohinfo').textContent")
        t('cel bez godzin – bez napisu o celu',n=='',n)
        await at(pg,'2027-01-11T21:55');await pg.evaluate("()=>{renderAlts()}")
        r=await via(pg,lambda r:r and 'zamknięte' in r[0]['t'])
        t('21:55 (dojazd ok. 22:03): „Przystanek Stacja Testowa: zamknięte, gdy dojedziemy – otwarcie jutro o 06:00” – czerwony, jeden wiersz',r==[{'t':'Przystanek Stacja Testowa: zamknięte, gdy dojedziemy – otwarcie jutro o 06:00','c':'off','role':'button'}],r)
        ea=await pg.evaluate("()=>{const m=projRoute(route,viaList[0].lat,viaList[0].lon,0,route.pts.length-2);return hmR(nowT()*1000+routeT(route,m.along)*1000)}")
        await pg.evaluate("()=>{document.querySelector('#ohvia>div').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.click('#ohvia>div');await pg.wait_for_timeout(300);d=await pg.evaluate(DLG);R=rows(d)
        t(f'dotknięcie: tydzień „Stacja Testowa”, poniedziałek [dziś|przyjazd ok. {ea}]',d is not None and d['p']=='Stacja Testowa' and R[:1]==[f'Poniedziałek [dziś|przyjazd ok. {ea}]: 06:00–22:00'] and ea in ('22:02','22:03','22:04'),(ea,R))
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{viaList[0].oh=undefined;renderAlts()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate(VIA)
        t('przystanek bez godzin – bez napisu',r==[],r)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
