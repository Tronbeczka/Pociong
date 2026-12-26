# Wersja 599: odmowa blokady wygaszania ekranu przy widocznej aplikacji – przy starcie jazdy (dotknięcie) komunikat „Ekran może się wygasić
# w czasie jazdy” z przyczyną (oszczędzanie baterii) i radą, raz na uruchomienie; „Ekran” w liście – ostrzeżenie do czasu udanej prośby;
# bez dotknięcia – bez komunikatu; w testach bez flagi – bez zmian.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v599.html');VER=os.environ.get('VER','wersja 599')
SCR="()=>new Promise(r=>{chkPhone().then(()=>setTimeout(()=>{const d=$('histbox').querySelector('.it.chk[data-k=\"scr\"]');const o=d?{st:d.classList[2],tx:d.querySelector('small').textContent}:null;$('histbox').style.display='none';r(o)},300))})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{window.__ns=[];const o=note;note=function(a,b){if(String(a).startsWith('Ekran może się wygasić'))window.__ns.push(a+'|'+b);return o.apply(this,arguments)}}")
        # bez flagi (testy): odmowa – bez komunikatu
        await pg.evaluate("async()=>{await wakeOn(true)}")
        t('w testach bez flagi: odmowa bez komunikatu',await pg.evaluate("()=>window.__ns.length")==0)
        r=await pg.evaluate(SCR)
        t('w testach bez flagi: „Ekran” w liście ✓',bool(r) and r['st']=='ok',r)
        # z flagą: przeglądarka odmawia (jak telefon w trybie oszczędzania)
        await pg.evaluate("async()=>{window.__wlDenyTest=true;await wakeOn(false)}")
        t('odmowa bez dotknięcia (np. powrót do aplikacji) – bez komunikatu',await pg.evaluate("()=>window.__ns.length")==0)
        r=await pg.evaluate(SCR)
        t('po odmowie: „Ekran” w liście – ostrzeżenie z przyczyną i radą',bool(r) and r['st']=='warn' and r['tx'].startswith('Telefon nie pozwolił aplikacji utrzymać włączonego ekranu – zwykle przy włączonym oszczędzaniu baterii') and 'wyłącz ten tryb albo ustaw dłuższe wygaszanie ekranu' in r['tx'],r)
        await pg.evaluate("async()=>{await wakeOn(true)}")
        ns=await pg.evaluate("()=>window.__ns.slice()")
        t('start jazdy (dotknięcie) przy odmowie: komunikat „Ekran może się wygasić w czasie jazdy” z przyczyną',len(ns)==1 and ns[0].startswith('Ekran może się wygasić w czasie jazdy|Telefon nie pozwolił aplikacji utrzymać włączonego ekranu'),ns)
        await pg.evaluate("async()=>{await wakeOn(true)}")
        t('kolejny start – bez powtórnego komunikatu (raz na uruchomienie)',await pg.evaluate("()=>window.__ns.length")==1)
        # prośba się udaje – „Ekran” znowu ✓
        await pg.evaluate("async()=>{const fake={released:false,addEventListener(){},release(){this.released=true;return Promise.resolve()}};navigator.wakeLock.request=()=>Promise.resolve(fake);wlS=null;await wakeOn(false)}")
        r=await pg.evaluate(SCR)
        t('udana prośba – „Ekran” w liście znowu ✓',bool(r) and r['st']=='ok',r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
