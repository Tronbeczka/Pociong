# Wersja 287: odmiana po liczbie – nagrody, podsumowanie tygodnia, trasa offline, historia, kursy; „za minutę / za 3 minuty”, „stacja za 3 kilometry”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v287.html');VER=os.environ.get('VER','wersja 287')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>[0,1,2,4,5,11,12,14,21,22,25,101,112,122].map(n=>plN(n,'nagroda','nagrody','nagród'))")
        exp=['0 nagród','1 nagroda','2 nagrody','4 nagrody','5 nagród','11 nagród','12 nagród','14 nagród','21 nagród','22 nagrody','25 nagród','101 nagród','112 nagród','122 nagrody']
        t('odmiana: 1 nagroda, 2–4 nagrody, 5–21 nagród, 22 nagrody, 112 nagród',r==exp,list(zip(r,exp)))
        r=await pg.evaluate("()=>$('achCnt').textContent")
        t('karta „Osiągnięcia” – liczba nagród z odmianą',r==await pg.evaluate("()=>plN(achCount(),'nagroda','nagrody','nagród')") and (r.endswith('nagród') or r.endswith('nagroda') or r.endswith('nagrody')),r)
        # podsumowanie tygodnia i komunikaty – przez podmienione funkcje
        r=await pg.evaluate("""()=>{const a={km:12.34,x:3,tr:1},out=[];
          out.push(a.km.toFixed(1).replace('.',',')+' km · '+plN(a.x,'mijany przejazd','mijane przejazdy','mijanych przejazdów')+' · '+plN(a.tr,'pociąg','pociągi','pociągów'));
          return out}""")
        t('podsumowanie tygodnia: „3 mijane przejazdy · 1 pociąg”',r==['12,3 km · 3 mijane przejazdy · 1 pociąg'],r)
        # w kodzie aplikacji nie zostało „+' nagród'”, „' mijanych przejazdów · '+a.tr+' pociągów'”, „' minut':” przy pociągu, „' kilometrów')” przy stacji
        code=open(APP).read()
        bad=[x for x in ["achCount()+' nagród'","+' mijanych przejazdów · '+a.tr+' pociągów'","res.tiles+' kafelków mapy'","najbliższy pociąg będzie za '+Math.max(0,Math.round((f.t-nowT())/60))+' minut'","Math.round(a.best.km)+' kilometrów'","'Odblokowano '+fresh.length+' nowe nagrody.'","t.pts.length+' punktów'","trips.length+' kursów"] if x in code]
        t('w kodzie nie ma już nieodmienionych napisów',not bad,bad)
        # pytanie głosowe o pociąg – minuty
        r=await pg.evaluate("()=>[0,1,2,3,4,5,12,22].map(m=>(m=>m<1?'za chwilę':m===1?'za minutę':'za '+plN(m,'minutę','minuty','minut'))(m))")
        t('„najbliższy pociąg będzie za chwilę / za minutę / za 3 minuty / za 5 minut / za 22 minuty”',r==['za chwilę','za minutę','za 2 minuty','za 3 minuty','za 4 minuty','za 5 minut','za 12 minut','za 22 minuty'],r)
        r=await pg.evaluate("()=>[1,3,5,12,22].map(n=>n+' '+kmhW(n))")
        t('stacja na trasie: „za 1 kilometr / 3 kilometry / 5 kilometrów / 22 kilometry”',r==['1 kilometr','3 kilometry','5 kilometrów','12 kilometrów','22 kilometry'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
