# Wersja 691: kraje z obrysów (Natural Earth 1:10m, uproszczone): ctryAt dla 42 miejsc (miasta, przejścia graniczne po obu stronach, morze, kraje spoza
# obsługiwanych), ctryBd (odległość od granicy), ctrySure (≥ 1,5 km od granicy), szybkość (20 000 zapytań)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v691.html');VER=os.environ.get('VER','wersja 691')
P=[['Görlitz DE',51.1466,14.9766,'DE'],['Zgorzelec PL',51.1520,15.0164,'PL'],['Frankfurt/O DE',52.3416,14.5507,'DE'],['Słubice PL',52.3500,14.5650,'PL'],
 ['Cieszyn PL',49.7490,18.6320,'PL'],['Gorzyczki PL',49.9306,18.3929,'PL'],['Věřňovice CZ',49.9160,18.3720,'CZ'],['Chyżne PL',49.4170,19.6670,'PL'],['Trstená SK',49.3610,19.6130,'SK'],
 ['Kudowa PL',50.4430,16.2440,'PL'],['Náchod CZ',50.4160,16.1630,'CZ'],['Kalvarija LT',54.4140,23.2280,'LT'],['Kaliningrad RU',54.7100,20.5100,None],['Salzburg AT',47.8000,13.0400,'AT'],
 ['Kufstein AT',47.5830,12.1700,'AT'],['Gries/Brenner AT',47.0400,11.4800,'AT'],['Vipiteno IT',46.8970,11.4300,None],['Bratislava SK',48.1480,17.1070,'SK'],['Hainburg AT',48.1460,16.9420,'AT'],
 ['Mosonmagyaróvár HU',47.8700,17.2700,'HU'],['Šentilj SI',46.6800,15.6500,'SI'],['Rosenbach AT',46.5800,14.0300,'AT'],['Hrušica SI',46.4700,14.0200,'SI'],['Basel CH',47.5600,7.5900,'CH'],
 ['Wrocław PL',51.1079,17.0385,'PL'],['Warszawa PL',52.2297,21.0122,'PL'],['Kraków PL',50.0647,19.9450,'PL'],['Gdańsk PL',54.3520,18.6466,'PL'],['Praga CZ',50.0755,14.4378,'CZ'],
 ['Wiedeń AT',48.2082,16.3738,'AT'],['Budapeszt HU',47.4979,19.0402,'HU'],['Berlin DE',52.52,13.405,'DE'],['Lublana SI',46.0569,14.5058,'SI'],['Zurych CH',47.3769,8.5417,'CH'],
 ['Wilno LT',54.6872,25.2797,'LT'],['Lwów UA',49.84,24.03,None],['Brześć BY',52.097,23.734,None],['Zagrzeb HR',45.815,15.9819,None],['Morze Bałtyckie',55.0,17.0,None],
 ['Szpindlerowy Młyn CZ',50.7260,15.6090,'CZ'],['Zakopane PL',49.2992,19.9496,'PL'],['Szczyrbskie Jezioro SK',49.1180,20.0560,'SK']]
VN=int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0
if VN>=703:   # od 703 obrysy także Włoch i Chorwacji
    for x in P:
        if x[0]=='Vipiteno IT':x[3]='IT'
        if x[0]=='Zagrzeb HR':x[3]='HR'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>typeof ctryAt!=='function'?['brak ctryAt']:P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",P)
        t(f'ctryAt: {len(P)} miejsc (miasta, przejścia graniczne, morze, kraje spoza obsługiwanych)',r==[],r)
        if r:
            await b.close();t.end();return
        q=await pg.evaluate("()=>({w:Math.round(ctryBd(51.1079,17.0385)),g:Math.round(ctryBd(49.9306,18.3929)),sg:ctrySure(49.9306,18.3929),sp:ctrySure(50.0755,14.4378),nm:CTRY_NM.CZ,gen:CTRY_GEN.CZ,nan:ctryAt(NaN,1)})")
        t('ctryBd/ctrySure: Wrocław daleko od granicy (≥ 30 km), Gorzyczki przy granicy (< 1,5 km → niepewne), Praga – CZ; nazwy „Czechy”/„Czech”',
          q['w']==30000 and q['g']<1500 and q['sg'] is None and q['sp']=='CZ' and q['nm']=='Czechy' and q['gen']=='Czech' and q['nan'] is None,q)
        ms=await pg.evaluate("()=>{const t0=performance.now();for(let i=0;i<20000;i++)ctryAt(49+((i*7919)%6000)/1000,14+((i*104729)%10000)/1000);return Math.round(performance.now()-t0)}")
        t('20 000 zapytań ctryAt w mniej niż 0,5 s',ms<500,ms)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
