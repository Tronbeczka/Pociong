# Wersja 297: liczby dziesiętne z przecinkiem w podsumowaniu jazdy i statystykach przejazdów; „2 postoje”, „5 postojów”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v297.html');VER=os.environ.get('VER','wersja 297')
XW=json.dumps({'101':{'n':2,'s':190,'lat':51.1,'lon':17.0},'102':{'n':5,'s':400,'lat':51.2,'lon':17.1},'103':{'n':1,'s':45,'lat':51.3,'lon':17.2}})
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','xwait':XW})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{showReport({dist:25900,stop:240,max:31,to:'Rynek',xs:new Set([1,2]),xw:190,xn:2,ds:0,cs:0},1620);
          const it=[...$('histbox').querySelectorAll('.it')].find(x=>x.querySelector('small').textContent==='Czekanie na przejazdach');return it?it.querySelector('b').textContent:null}""")
        t('podsumowanie jazdy: „3,2 min (2 razy)”',r=='3,2 min (2 razy)',r)
        await pg.evaluate("()=>{$('histbox').style.display='none';$('xstat').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({p:$('histbox').querySelector('p').textContent,s:[...$('histbox').querySelectorAll('.it small')].map(x=>x.textContent)})")
        t('statystyki: „Czekanie na przejazdach: 8 razy, razem 10,6 min.”',r['p']=='Czekanie na przejazdach: 8 razy, razem 10,6 min.',r['p'])
        t('wiersze: „5 postojów · śr. 80 s · razem 6,7 min”, „2 postoje …”, „1 postój …”',len(r['s'])==3 and r['s'][0].startswith('5 postojów · śr. 80 s · razem 6,7 min') and r['s'][1].startswith('2 postoje · śr. 95 s · razem 3,2 min') and r['s'][2].startswith('1 postój · śr. 45 s · razem 0,8 min'),r['s'])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
