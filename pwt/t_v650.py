# Wersja 650: lista „Przed nami” – przystanek po drodze z nazwą („Przystanek: Stacja Testowa”) i z godzinami otwarcia: zamknięty w chwili dojazdu –
# „przyjazd ok. HH:MM · zamknięte, gdy dojedziemy”; otwarty – bez dopisku; przystanek bez nazwy – „Przystanek po drodze”
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v650.html');VER=os.environ.get('VER','wersja 650')
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));V=(51.1079,17.0385+6000/KX);B=(51.1079,17.0385+20000/KX)
def seg(P,Q,n):return [(P[0],P[1]+(Q[1]-P[1])*k/n) for k in range(n+1)]
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
async def osrm(route,req):
    r1=seg(A,V,24);r2=seg(V,B,56);co=[[b,a] for a,b in r1+r2[1:]];d1=L(r1);d2=L(r2)
    leg=lambda P,Q,d:{'steps':[{'maneuver':{'type':'depart','location':[P[1],P[0]]},'name':'Testowa','distance':d,'duration':d/12},{'maneuver':{'type':'arrive','location':[Q[1],Q[0]]},'name':'','distance':0,'duration':0}],'distance':d,'duration':d/12}
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':[{'geometry':{'type':'LineString','coordinates':co},'distance':d1+d2,'duration':(d1+d2)/12,'legs':[leg(A,V,d1),leg(V,B,d2)]}]}))
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
ROWS="()=>[...document.querySelectorAll('#stepList .slT')].map(T=>{const b=T.querySelector('b'),s=[...T.querySelectorAll('small')].map(x=>x.textContent).find(x=>/^przyjazd ok\\./.test(x));return s?[b?b.textContent:'',s]:null}).filter(Boolean)"
async def start(pg,via):
    await pg.evaluate("(a)=>{F.via.pt=a[0];F.via.el.value=a[0].label||'Punkt';F.to.pt={lat:a[1][0],lon:a[1][1],label:'Cel'};F.to.el.value='Cel';$('pick').style.display='flex';$('go').click()}",[via,list(B)])
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none'&&nav&&viaList.length===1)"):return True
        await pg.wait_for_timeout(250)
    return False
async def rows(pg):
    await pg.evaluate("()=>{try{stepListClose()}catch(e){}$('evToast').style.display='none';stepListOpen()}");await pg.wait_for_timeout(400)
    return await pg.evaluate(ROWS)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T12:00')
        ok=await start(pg,{'lat':V[0],'lon':V[1],'label':'Stacja Testowa, Wrocław','oh':'Mo-Su 06:00-22:00'})
        R=await rows(pg)
        t('przystanek z nazwą: „Przystanek: Stacja Testowa”, w południe bez dopisku; cel – „Cel podróży”/manewr z godziną',ok and len(R)>=2 and R[0][0]=='Przystanek: Stacja Testowa' and re.match(r'^przyjazd ok\. \d\d:\d\d$',R[0][1]) is not None,(ok,R))
        if not R:
            await b.close();t.end();return
        await at(pg,'2027-01-11T21:55')
        R=await rows(pg)
        t('o 21:55 (dojazd do przystanku po 22:00): „przyjazd ok. HH:MM · zamknięte, gdy dojedziemy”',R and R[0][0]=='Przystanek: Stacja Testowa' and re.match(r'^przyjazd ok\. \d\d:\d\d · zamknięte, gdy dojedziemy$',R[0][1]) is not None,R)
        t('cel bez godzin – bez dopisku',R and len(R)>=2 and re.match(r'^przyjazd ok\. \d\d:\d\d$',R[-1][1]) is not None,R)
        await pg.evaluate("()=>{stepListClose();clearRoute();F.via.pt=null;F.via.el.value=''}");await pg.wait_for_timeout(300)
        ok=await start(pg,{'lat':V[0],'lon':V[1]})
        R=await rows(pg)
        t('przystanek bez nazwy – „Przystanek po drodze”',ok and R and R[0][0]=='Przystanek po drodze',(ok,R))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
