# Wersja 612: „Przed nami” – wiersz „Strefa czystego transportu” (zielona ikona liścia, miasto i wymaganie, odległość; dotknięcie – podgląd miejsca);
# „co przed nami” głosem z „strefa czystego transportu”; strefa zapowiedziana – bez wiersza; po wjeździe wiersz znika
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v612.html');VER=os.environ.get('VER','wersja 612')
OUT='/tmp/shots/v612';os.makedirs(OUT,exist_ok=True)
C=(51.081269,17.008625)
def zone(c,dy=.0045,dx=.0072,**tags):
    la,lo=c;r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
ROWS="""()=>{stepListOpen();const R=[...document.querySelectorAll('#stepList .slL>div')].map(r=>({t:(r.querySelector('.slT b')||{}).textContent||'',s:(r.querySelector('.slT small')||{}).textContent||'',
  d:(r.querySelector('.slD')||{}).textContent||'',ic:(r.querySelector('.slI')||{}).className||'',pv:r.classList.contains('pv')}));return R.filter(x=>/Strefa czystego/.test(x.t))}"""
async def start(p,z):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','mopOn':'false','pkOn':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await pg.evaluate(INJ,z)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3&&route.sct!==undefined)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await pg.wait_for_timeout(500)
    return b,pg,logs
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await start(p,[zone(C)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        R=await pg.evaluate(ROWS)
        t('„Przed nami”: „Strefa czystego transportu” – „Wrocław – wjadą tylko auta spełniające jej wymagania”, ok. 3,5 km, zielona ikona, podgląd miejsca',
          len(R)==1 and R[0]['s']=='Wrocław – wjadą tylko auta spełniające jej wymagania' and R[0]['d'] in ('3,4 km','3,5 km','3,6 km') and 'slI z' in R[0]['ic'] and R[0]['pv'],R)
        await pg.screenshot(path=f'{OUT}/t_list_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{try{stepListClose()}catch(e){}}")
        q=await pg.evaluate("()=>{const s=aheadSay(60);return s}")
        t('„co przed nami” głosem: „… Za 3 kilometry strefa czystego transportu…”',bool(re.search(r'Za (3|4) kilometry strefa czystego transportu',q or '')),q)
        # po wjeździe – bez wiersza
        q=await pg.evaluate("()=>{route.along=route.sct[0].al+50;stepListOpen();const n=[...document.querySelectorAll('#stepList .slL>div')].filter(r=>/Strefa czystego/.test(r.textContent)).length;stepListClose();return n}")
        t('w strefie (po wjeździe) – bez wiersza',q==0,q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await start(p,[zone(C,start_date='2099-03-01')])
        R=await pg.evaluate(ROWS)
        t('strefa zapowiedziana (od 2099) – bez wiersza',R==[],R)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
