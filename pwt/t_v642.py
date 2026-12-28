# Wersja 642: wyniki wyszukiwania (Photon) – rodzaj miejsca przed adresem: „apteka · Wrocław, 50-001”, „stacja paliw · …”, „ulica · …”,
# „wieś · …”, „sklep · …” (nieznany rodzaj sklepu); bez rodzaju (adres, nieznany klucz) – adres jak dotąd
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v642.html');VER=os.environ.get('VER','wersja 642')
def f(name,lon,lat,**p):
    pr=dict({'name':name,'city':'Wrocław','postcode':'50-001'},**p)
    return {'type':'Feature','geometry':{'type':'Point','coordinates':[lon,lat]},'properties':pr}
FEAT=[f('Apteka Testowa',17.03,51.11,osm_type='N',osm_id=1,osm_key='amenity',osm_value='pharmacy'),
      f('Orlen',17.04,51.10,osm_type='N',osm_id=2,osm_key='amenity',osm_value='fuel'),
      f('Kasztanowa',17.05,51.12,osm_type='W',osm_id=3,osm_key='highway',osm_value='residential',type='street'),
      f('Kąty',16.77,51.03,osm_type='N',osm_id=4,osm_key='place',osm_value='village',postcode=None),
      f('Sklep Dziwny',17.06,51.13,osm_type='N',osm_id=5,osm_key='shop',osm_value='e-cigarette'),
      f('Kasztanowa 5',17.07,51.14,osm_type='W',osm_id=6,osm_key='building',osm_value='house',type='house')]
for x in FEAT:
    x['properties']={k:v for k,v in x['properties'].items() if v is not None}
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'type':'FeatureCollection','features':FEAT}))
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/**',photon)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        r=await pg.evaluate("async()=>(await geoPhoton('test',{lat:51.1,lon:17.03})).map(x=>[x.title,x.sub,x.label])")
        exp=[['Apteka Testowa','apteka · Wrocław, 50-001','Apteka Testowa, Wrocław'],['Orlen','stacja paliw · Wrocław, 50-001','Orlen, Wrocław'],
             ['Kasztanowa','ulica · Wrocław, 50-001','Kasztanowa, Wrocław'],['Kąty','wieś · Wrocław','Kąty, Wrocław'],['Sklep Dziwny','sklep · Wrocław, 50-001','Sklep Dziwny, Wrocław'],
             ['Kasztanowa 5','Wrocław, 50-001','Kasztanowa 5, Wrocław']]
        t('rodzaj miejsca przed adresem (apteka, stacja paliw, ulica, wieś, sklep); adres domu bez rodzaju; nazwa do pola celu bez zmian',r==exp,r)
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        await pg.fill('#srchIn','test')
        for _ in range(30):
            n=await pg.evaluate("()=>document.querySelectorAll('#srchSug>div small').length")
            if n>=6:break
            await pg.wait_for_timeout(200)
        s=await pg.evaluate("()=>[...document.querySelectorAll('#srchSug>div')].map(d=>(d.querySelector('small')||{}).textContent)")
        t('wyszukiwarka na mapie: podpowiedzi z rodzajem',len(s)>=2 and s[0]=='apteka · Wrocław, 50-001' and s[1]=='stacja paliw · Wrocław, 50-001',s)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
