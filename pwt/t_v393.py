# Wersja 393: nowa trasa głosem („jedź do domu”, nazwa z ulubionych, adres) – od auta, bez przystanków i startu wpisanych w planerze;
# „Jedź” w planerze nadal z przystankami
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v393.html');VER=os.environ.get('VER','wersja 393')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[]}
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'geometry':{'type':'Point','coordinates':[16.77,51.03]},'properties':{'name':'Oława','city':'Oława','state':'dolnośląskie'}}]}))
SETUP="()=>{F.from.el.value='Rynek';F.from.pt={lat:51.11,lon:17.032,label:'Rynek'};F.via.el.value='Sky Tower';F.via.pt={lat:51.0945,lon:17.019,label:'Sky Tower'}}"
ST="()=>({from:F.from.el.value,via:F.via.el.value,vl:viaList.length,st:route&&route.pts?Math.round(dist(route.pts[0][0],route.pts[0][1],51.1079,17.0385)):null})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        for ph,dest in (('jedź do domu',(51.12,17.0)),('jedź do działki',(51.05,16.95)),('jedź do Oławy',(51.03,16.77))):
            await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}try{$('closeNav').click()}catch(e){}$('pick').style.display='none'}");await pg.wait_for_timeout(300)
            await pg.evaluate(SETUP)
            await pg.evaluate("(x)=>window.voiceCmd(x)",ph)
            ok=await settle(pg,f"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,{dest[0]},{dest[1]})<400&&!rerouting")
            r=await pg.evaluate(ST)
            t(f'„{ph}” – trasa od auta, bez przystanku i startu z planera',ok and r['from']=='' and r['via']=='' and r['vl']==0 and r['st'] is not None and r['st']<150,(ok,r))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{F.via.el.value='Sky Tower';F.via.pt={lat:51.0945,lon:17.019,label:'Sky Tower'}}")
        await plan(pg,51.03,16.77)
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.03,16.77)<300&&!rerouting")
        r=await pg.evaluate(ST)
        t('„Jedź” w planerze – nadal z przystankiem',ok and r['vl']==1 and r['via']=='Sky Tower',(ok,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
