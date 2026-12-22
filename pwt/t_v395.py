# Wersja 395: „Jedź” przy wpisanym, niewybranym adresie – wyszukanie i pierwszy wynik (własne miejsca najpierw); nic nie znalezione – komunikat
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v395.html');VER=os.environ.get('VER','wersja 395')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
GEO="""()=>{window.__gq=[];window.__off=false;geocode=async q=>{window.__gq.push(q);await new Promise(r=>setTimeout(r,150));if(window.__off)throw new TypeError('Failed to fetch');
  if(/xyz/.test(q))return [];return [{title:'Cel '+q,sub:'Wrocław',label:'Cel '+q+', Wrocław',lat:51.03,lon:16.77},{title:'Inny',sub:'',label:'Inny',lat:51.2,lon:17.2}]}}"""
ST="()=>({to:F.to.el.value,tp:!!F.to.pt,via:F.via.el.value,vl:viaList.length,inf:$('rinfo').textContent,pick:$('pick').style.display,r:!!route,end:endPt?[Math.round(endPt.lat*100),Math.round(endPt.lon*100)]:null})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def typ(pg,sel,txt):
    await pg.click(sel);await pg.keyboard.press('Control+A');await pg.keyboard.press('Backspace');await pg.keyboard.type(txt,delay=5)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(GEO)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await typ(pg,'#to','xyzxyz');await pg.click('#go')
        await settle(pg,"()=>/^Błąd/.test($('rinfo').textContent)",8000);r=await pg.evaluate(ST)
        t('nic nie znalezione – „nie znaleziono „xyzxyz” – popraw cel”, planer zostaje',r['inf']=='Błąd: nie znaleziono „xyzxyz” – popraw cel' and r['pick']=='flex' and not r['r'],r)
        await typ(pg,'#to','Sky');await pg.click('#go')
        ok=await settle(pg,"()=>!!route&&!!endPt&&!rerouting")
        r=await pg.evaluate(ST)
        t('wpisany cel bez podpowiedzi – „Jedź” wyszukuje i prowadzi do pierwszego wyniku',ok and r['to']=='Cel Sky, Wrocław' and r['tp'] and r['end']==[5103,1677] and r['pick']=='none',r)
        await pg.evaluate("()=>{try{$('closeNav').click()}catch(e){}}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await typ(pg,'#via','Dzia');await pg.evaluate("()=>{F.to.el.value='Cel';F.to.pt={lat:51.03,lon:16.77,label:'Cel'}}")
        await pg.click('#go')
        ok=await settle(pg,"()=>!!route&&viaList.length===1&&!rerouting")
        r=await pg.evaluate(ST)
        t('wpisany przystanek „Dzia” – własne miejsce „Działka” (ulubione) jako przystanek',ok and r['via']=='Działka',r)
        await pg.evaluate("()=>{try{$('closeNav').click()}catch(e){}window.__off=true}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner();tripFresh()}");await pg.wait_for_timeout(300)
        await typ(pg,'#to','Legnicka');await pg.click('#go')
        await settle(pg,"()=>/^Błąd/.test($('rinfo').textContent)",8000);r=await pg.evaluate(ST)
        t('bez internetu – komunikat o połączeniu, planer zostaje',r['inf'].startswith('Błąd: ') and 'nie znaleziono' not in r['inf'] and r['pick']=='flex',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
