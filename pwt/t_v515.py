# Wersja 515: koniec jazdy z godziną celu – „· 8 min przed czasem” / „· 6 min po czasie” / „· na czas” w opisie przyjazdu, a w historii
# przejazdów „· na HH:MM: …”; bez godziny celu – po staremu (przejazd syntetyczny, goalT podmienione)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v515.html');VER=os.environ.get('VER','wersja 515')
FIN="""(m)=>{showReport=()=>{};const g0=goalT;goalT=()=>m==null?null:Date.now()-m*60000;
  trip={t0:Date.now()-20*60000,to:'Kąty Wrocławskie',km:25.9,est:21*60,xs:new Set([1,2]),xw:0,xwm:{},a:{lat:51.1079,lon:17.0385},b:{lat:51.03,lon:16.77}};
  let out;try{out=finishTrip()}finally{goalT=g0}const h=JSON.parse(localStorage.getItem('hist')||'[]')[0];return {out,g:h&&h.g,gl:h&&h.gl}}"""
HIST="()=>{$('hist').click();const e=$('histbox').querySelector('.it small'),t=e?e.textContent:null;$('histbox').style.display='none';return t}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':'[]','typ':'{}'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate(FIN,-8)
        t('8 min przed czasem – „· 8 min przed czasem” w opisie przyjazdu, godzina celu i spóźnienie w historii',r['out'].endswith(' · 8 min przed czasem') and r['gl']==-8 and r['g'] is not None,r)
        h=await pg.evaluate(HIST)
        t('… historia: „· na HH:MM: 8 min przed czasem”',bool(h) and bool(re.search(r' · na \d\d:\d\d: 8 min przed czasem$',h)),h)
        r=await pg.evaluate(FIN,6)
        t('6 min po czasie – „· 6 min po czasie”',r['out'].endswith(' · 6 min po czasie') and r['gl']==6,r)
        r=await pg.evaluate(FIN,1)
        t('minuta po – „· na czas”',r['out'].endswith(' · na czas'),r)
        h=await pg.evaluate(HIST)
        t('… historia: „· na HH:MM: na czas”',bool(h) and bool(re.search(r' · na \d\d:\d\d: na czas$',h)),h)
        r=await pg.evaluate(FIN,None)
        t('bez godziny celu – bez dopisku, w historii bez godziny',' przed czasem' not in r['out'] and ' po czasie' not in r['out'] and 'na czas' not in r['out'] and r['g'] is None,r)
        h=await pg.evaluate(HIST)
        t('… historia bez „· na …”',bool(h) and ' · na ' not in h,h)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
