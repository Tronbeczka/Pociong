# Wersja 595: „Sprawdź telefon przed jazdą” – wiersz „Wersja aplikacji”: „Wersja N.” (bez udanego sprawdzenia), „Wersja N – aktualna.” (po udanym
# sprawdzeniu wersja.json), „Jest nowsza wersja (M, masz N)…” z „Odśwież”; verCheck zapisuje chwilę udanego sprawdzenia (verOkAt).
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v595.html');VER=os.environ.get('VER','wersja 595')
ROW="()=>new Promise(r=>{chkPhone().then(()=>setTimeout(()=>{const d=$('histbox').querySelector('.it.chk[data-k=\"ver\"]');const o=d?{st:d.classList[2],tx:d.querySelector('small').textContent,a:(d.querySelector('.chkA')||{}).textContent||''}:null;$('histbox').style.display='none';r(o)},300))})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        n=int(VER.split()[-1])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        r=await pg.evaluate("()=>{window.verOkAt=0;verNew=0;return ("+ROW+")()}")
        t('bez udanego sprawdzenia: „Wersja N.” (✓)',bool(r) and r['st']=='ok' and r['tx']=='Wersja %d.'%n,r)
        # verCheck z odpowiedzią serwera: ta sama wersja – zapisana chwila sprawdzenia
        await pg.evaluate("(v)=>{window.__of=window.__of||window.fetch;window.__vv=v;window.fetch=function(u,o){if(/wersja\\.json/.test(String(u)))return Promise.resolve(new Response(JSON.stringify({v:window.__vv}),{status:200,headers:{'content-type':'application/json'}}));return window.__of.apply(this,arguments)}}",n)
        ok=await pg.evaluate("async()=>{verAt=0;await verCheck(true);return !!window.verOkAt&&!verNew}")
        t('verCheck: udane sprawdzenie zapisuje chwilę (verOkAt), bez nowszej wersji',ok)
        r=await pg.evaluate(ROW)
        t('po udanym sprawdzeniu: „Wersja N – aktualna.” (✓)',bool(r) and r['st']=='ok' and r['tx']=='Wersja %d – aktualna.'%n,r)
        # nowsza wersja na serwerze
        await pg.evaluate("(v)=>{window.__vv=v}",n+2)
        await pg.evaluate("async()=>{verAt=0;await verCheck(true)}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{try{if($('dlg').classList.contains('open'))$('dlgNo').click()}catch(e){}}")
        r=await pg.evaluate(ROW)
        t('nowsza wersja: ostrzeżenie „Jest nowsza wersja (N+2, masz N)…” i „Odśwież”',bool(r) and r['st']=='warn' and r['tx'].startswith('Jest nowsza wersja (%d, masz %d) – odśwież'%(n+2,n)) and r['a']=='Odśwież',r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
