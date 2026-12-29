# Wersja 666: podsumowanie po dojechaniu – „Paliwo (szacunkowo): ok. 9,4 l · ok. 58 zł” (spalanie i cena z opcji paliwa), bez ceny – sama ilość,
# auto elektryczne – „Energia (szacunkowo): ok. 23 kWh · ok. 27 zł”; bez spalania albo przy krótkiej jeździe – bez wiersza
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v666.html');VER=os.environ.get('VER','wersja 666')
REP="""(a)=>{fuel.cons=a.c;fuel.price=a.p;fuel.ev=a.ev;showReport({dist:a.d,stop:600,max:30,xs:new Set([1,2]),xw:0,xn:0,ds:0,to:'Kraków'},5400);
  const R=Object.fromEntries([...document.querySelectorAll('#histbox .it')].map(d=>[d.querySelector('small').textContent,d.querySelector('b').textContent]));$('histbox').style.display='none';return R}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        r=await pg.evaluate(REP,{'c':7.5,'p':6.2,'ev':False,'d':125000})
        t('125 km, 7,5 l/100 km, 6,20 zł: „Paliwo (szacunkowo): ok. 9,4 l · ok. 58 zł”',r.get('Paliwo (szacunkowo)')=='ok. 9,4 l · ok. 58 zł',r)
        if 'Paliwo (szacunkowo)' not in r:
            await b.close();t.end();return
        k=list(r.keys())
        t('wiersz po „Przejazdy kolejowe”',k.index('Paliwo (szacunkowo)')==k.index('Przejazdy kolejowe')+1,k)
        r=await pg.evaluate(REP,{'c':7.5,'p':0,'ev':False,'d':125000})
        t('bez ceny: „ok. 9,4 l”',r.get('Paliwo (szacunkowo)')=='ok. 9,4 l',r)
        r=await pg.evaluate(REP,{'c':18,'p':1.2,'ev':True,'d':125000})
        t('elektryczne: „Energia (szacunkowo): ok. 23 kWh · ok. 27 zł”',r.get('Energia (szacunkowo)')=='ok. 23 kWh · ok. 27 zł' and 'Paliwo (szacunkowo)' not in r,r)
        r=await pg.evaluate(REP,{'c':0,'p':6.2,'ev':False,'d':125000})
        t('bez spalania – bez wiersza',not any('szacunkowo' in x for x in r),r)
        r=await pg.evaluate(REP,{'c':7.5,'p':6.2,'ev':False,'d':300})
        t('krótka jazda (300 m) – bez wiersza',not any('szacunkowo' in x for x in r),r)
        r=await pg.evaluate(REP,{'c':6,'p':6.5,'ev':False,'d':12000})
        t('12 km: „ok. 0,7 l · ok. 4,7 zł”',r.get('Paliwo (szacunkowo)')=='ok. 0,7 l · ok. 4,7 zł',r)
        await pg.evaluate("()=>{fuel.cons=0;fuel.price=0;fuel.ev=false}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
