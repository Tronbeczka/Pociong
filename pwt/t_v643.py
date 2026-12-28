# Wersja 643: podpowiedzi wyszukiwania – odległość od auta w linii prostej z prawej strony wiersza (wyszukiwarka na mapie i pole celu w planerze),
# rysowana przez CSS (::after) – treść wiersza (nazwa, opis) bez zmian; miejsce na nią z prawej (nazwa się nie nakłada); bez pozycji GPS – bez odległości
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v643.html');VER=os.environ.get('VER','wersja 643')
OUT='/tmp/shots/v643';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def f(name,dn,de):
    return {'type':'Feature','geometry':{'type':'Point','coordinates':[LO+de/(111195*math.cos(math.radians(LA))),LA+dn/111195]},'properties':{'name':name+' z bardzo długą nazwą sklepu sieciowego','city':'Wrocław'}}
FEAT=[f('Sklep A',640,0),f('Sklep B',0,1600),f('Sklep C',-12400,0)]
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'type':'FeatureCollection','features':FEAT}))
ROWS="""(sel)=>[...document.querySelectorAll(sel)].map(d=>{const b=d.querySelector('b'),a=getComputedStyle(d,'::after'),c=a.content,rd=d.getBoundingClientRect(),rb=b.getBoundingClientRect();
  const k=c&&c!=='none'&&c!=='normal'?c.replace(/^"|"$/g,'').replace(/\\u00a0/g,' '):null;
  return {s:(d.querySelector('small')||{}).textContent,k,txt:d.textContent,pr:parseFloat(getComputedStyle(d).paddingRight),ov:k?rb.right>rd.right-70:null,pos:a.position}})"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=360,h=780,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/**',photon)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        await pg.fill('#srchIn','sklep')
        for _ in range(30):
            if await pg.evaluate("()=>document.querySelectorAll('#srchSug>div[data-dk]').length>=3"):break
            await pg.wait_for_timeout(200)
        R=await pg.evaluate(ROWS,'#srchSug>div')
        t('wyszukiwarka: odległości „640 m”, „1,6 km”, „12 km”; opis bez zmian („Wrocław”), treść wiersza bez odległości',[x['k'] for x in R[:3]]==['640 m','1,6 km','12 km'] and all(x['s']=='Wrocław' and 'km' not in x['txt'] and ' m' not in x['txt'] for x in R[:3]),R)
        t('miejsce na odległość z prawej (nazwa się nie nakłada), odległość w wierszu',all(x['ov'] is False and x['pr']>=70 and x['pos']=='absolute' for x in R[:3]),R)
        await pg.screenshot(path=f'{OUT}/srch_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('srchX').click();showPlanner()}");await pg.wait_for_timeout(300)
        await pg.fill('#to','sklep')
        for _ in range(30):
            if await pg.evaluate("()=>document.querySelectorAll('#sug>div[data-dk]').length>=3"):break
            await pg.wait_for_timeout(200)
        R=await pg.evaluate(ROWS,'#sug>div')
        t('planer (pole celu): te same odległości, bez nachodzenia',[x['k'] for x in R[:3]]==['640 m','1,6 km','12 km'] and all(x['ov'] is False and x['pr']>=70 for x in R[:3]),R)
        cls=await pg.evaluate("()=>[...document.querySelectorAll('#sug>div')].map(d=>d.className)")
        t('klasa wiersza bez zmian',all(c=='' for c in cls[:3]),cls)
        await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{gpsOk=null;last=null}")
        await pg.fill('#to','sklepy')
        for _ in range(30):
            if await pg.evaluate("()=>document.querySelectorAll('#sug>div').length>=3"):break
            await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(600)
        n=await pg.evaluate("()=>document.querySelectorAll('#sug>div[data-dk]').length")
        t('bez pozycji GPS – bez odległości',n==0,n)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
