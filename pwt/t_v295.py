# Wersja 295: polecenia głosowe – „pomoc” (lista przykładów na ekranie i krótko głosem), podpowiedź po niezrozumianym poleceniu,
# przycisk „Polecenia głosowe – przykłady” w ustawieniach, „zaparkowałam”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v295.html');VER=os.environ.get('VER','wersja 295')
DLG="()=>$('dlg').classList.contains('open')?{t:$('dlgT').textContent,h:($('dlgP').querySelector('.vhh')||{}).textContent,n:[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent)}:null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        t('(test) przeglądarka rozpoznaje mowę – polecenia głosowe dostępne',await pg.evaluate("()=>typeof window.voiceCmd==='function'"))
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>window.voiceCmd('co mogę powiedzieć')");await pg.wait_for_timeout(400)
        d=await pg.evaluate(DLG);sp=await pg.evaluate("()=>window.__sp.slice()");nh=await pg.evaluate("()=>VHELP.length")   # (wersja 301) liczba grup z tablicy przykładów
        t('„co mogę powiedzieć”: okienko „Polecenia głosowe” z przykładami',d and d['t']=='Polecenia głosowe' and d['h']=='Dotknij mikrofonu i powiedz na przykład:' and len(d['n'])==nh and d['n'][0].startswith('„Jedź do domu”') and any('„Gdzie jestem?”' in x for x in d['n']),d)
        t('… i krótko głosem',any(x.startswith('Na przykład: jedź do domu') for x in sp),sp)
        await pg.evaluate("()=>$('dlgOk').click()")
        await pg.evaluate("()=>{window.__sp=[]}")
        await pg.evaluate("()=>window.voiceCmd('zrób mi kawę')");await pg.wait_for_timeout(300)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('niezrozumiane: „Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.”',sp==['Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.'],sp)
        await pg.evaluate("()=>{window.__sp=[]}")
        await pg.evaluate("()=>window.voiceCmd('zaparkowałam')");await pg.wait_for_timeout(300)
        sp=await pg.evaluate("()=>window.__sp.slice()");park=await pg.evaluate("()=>!!LSget('park',null)")
        t('„zaparkowałam” – zapisane miejsce parkowania',park and any(x in sp for x in ('Zapisałem miejsce parkowania','Zapisano miejsce parkowania')),(park,sp))   # (wersja 309) „Zapisano…”
        # ustawienia
        await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(300)
        await pg.fill('#sFind','polecenia');await pg.wait_for_timeout(300)
        L=await pg.evaluate("()=>[...$('sFindRes').querySelectorAll('button')].map(b=>b.querySelector('b').textContent)")
        t('szukanie w ustawieniach: „Polecenia głosowe – przykłady”',L and L[0]=='Polecenia głosowe – przykłady',L)
        await pg.click('#sFindRes button:has-text("Polecenia głosowe – przykłady")');await pg.wait_for_timeout(500)
        await pg.evaluate("()=>$('vhelp').click()");await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG)
        t('przycisk w „Głos i dźwięk” otwiera przykłady',d and d['t']=='Polecenia głosowe',d)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
