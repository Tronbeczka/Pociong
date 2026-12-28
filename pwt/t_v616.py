# Wersja 616: podgląd wyszukanego miejsca w strefie czystego transportu – „🌿 W strefie czystego transportu” (miasto i wymaganie);
# zapowiedziana – „Strefa czystego transportu od …”; miejsce poza strefą i strefy wyłączone – bez komunikatu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v616.html');VER=os.environ.get('VER','wersja 616')
def zone(la,lo,dy,dx,**tags):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
SPY="()=>{window.__ts=[];if(!window.__etO){window.__etO=evToast;evToast=function(a,b){window.__ts.push([a,b]);return window.__etO.apply(this,arguments)}}}"
async def look(pg,la,lo):
    await pg.evaluate("()=>{window.__ts=[]}")
    await pg.evaluate("(a)=>{enterBrowse({title:'Testowe miejsce',sub:'',label:'Testowe miejsce, Wrocław',lat:a[0],lon:a[1]})}",[la,lo])
    await pg.wait_for_timeout(1400)
    r=await pg.evaluate("()=>window.__ts.filter(x=>/strefie czystego|Strefa czystego/.test(x[0]||''))")
    await pg.evaluate("()=>{try{brwHome(false)}catch(e){}}");await pg.wait_for_timeout(500)
    return r
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=900)
        await pg.evaluate(SPY)
        Z=(51.1099,17.0326,.004,.006)   # strefa wokół Rynku
        await pg.evaluate(INJ,[zone(*Z)])
        r=await look(pg,51.1099,17.0326)
        t('podgląd miejsca w strefie: „🌿 W strefie czystego transportu” – „Wrocław – wjadą tylko auta spełniające jej wymagania (normy emisji spalin).”',
          r==[['🌿 W strefie czystego transportu','Wrocław – wjadą tylko auta spełniające jej wymagania (normy emisji spalin).']],r)
        r=await look(pg,51.1250,17.0326)
        t('miejsce poza strefą – bez komunikatu',r==[],r)
        await pg.evaluate(INJ,[zone(*Z,start_date='2099-03-01')])
        r=await look(pg,51.1099,17.0326)
        t('strefa zapowiedziana: „🌿 Strefa czystego transportu od 1 marca 2099”',len(r)==1 and r[0][0]=='🌿 Strefa czystego transportu od 1 marca 2099',r)
        await pg.evaluate(INJ,[zone(*Z)])
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'))}")
        r=await look(pg,51.1099,17.0326)
        t('strefy wyłączone – bez komunikatu',r==[],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
