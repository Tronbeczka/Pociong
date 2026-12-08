# Wersja 215: pełna mapa trasy w telefonie (oba przyciski pobierają to samo: mapa z14 + widoki oddalone z12/z10/z8, przejazdy, znaki i światła, pasy, fotoradary,
# wysokość terenu) i samoczynne pobieranie po wyznaczeniu trasy (ustawienie: przez Wi-Fi / zawsze / tylko przyciskiem).
# APP=/tmp/app/v215.html VER="wersja 215" python3 t_v215.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v215.html');VER=os.environ.get('VER','wersja 215')
INSTR=r"""()=>{window.__c={tb:{},sg:0,ln:0,cam:0,xs:0,dem:0,ro:0};const W=(n,f)=>{const o=window[n];window[n]=function(){f.apply(this,arguments);return o.apply(this,arguments)}};
  W('tileBuf',(tpl,z)=>{__c.tb[z]=(__c.tb[z]||0)+1});W('sgFetchCell',()=>__c.sg++);W('lnLoadCell',()=>__c.ln++);W('camCell',()=>__c.cam++);W('xStaticRoute',()=>__c.xs++);W('demPrefetchRoute',()=>__c.dem++);W('routeOffline0',()=>__c.ro++)}"""
async def wait_done(pg,el,ms=90000):
    for _ in range(ms//500):
        tx=await pg.evaluate(f"$('{el}').textContent")
        if tx.startswith('Gotowe') or tx.startswith('Nie udało'):return tx
        await pg.wait_for_timeout(500)
    return await pg.evaluate(f"$('{el}').textContent")
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1095,lon=17.03,app=APP)
        await goto(pg,51.1095,17.03,hd=90,speed=0,zoom=None,tilt=0,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        s=await pg.evaluate("()=>{const e=$('offAuto');return {v:e.value,inData:!!e.closest('.sc[data-g=\"data\"]'),opts:[...e.options].map(o=>o.textContent),btn:$('dlroute').textContent}}")
        t('ustawienie „Mapa trasy offline” w Ustawieniach → Historia i dane, domyślnie: sama, przez Wi-Fi',s['v']=='wifi' and s['inData'] and len(s['opts'])==3,s)
        await pg.evaluate("()=>{const e=$('offAuto');e.value='off';e.onchange()}")
        await pg.evaluate(INSTR)
        for k in range(3):await fix(pg,51.1095,17.03,90,0);await pg.wait_for_timeout(300)
        await plan(pg,51.1117,17.0596);await pg.wait_for_timeout(6000)
        c0=await pg.evaluate("window.__c.ro")
        t('„tylko przyciskiem”: po wyznaczeniu trasy nic się samo nie pobiera',c0==0,c0)
        # przycisk w planerze: całość
        await pg.evaluate("()=>{$('dlmap').click()}")
        tx=await wait_done(pg,'dlst')
        c=await pg.evaluate("window.__c");P('przycisk w planerze:',tx,c)
        exp=await pg.evaluate("""()=>{const R=route,o={};for(const [z,step] of [[14,500],[12,2000],[10,6000],[8,20000]]){const n=Math.pow(2,z),S=new Set();for(let d=0;d<=R.len+step;d+=step){const q=routeAt(R,Math.min(d,R.len)),tx=Math.floor((q[1]+180)/360*n),ty=Math.floor((1-Math.log(Math.tan(rad(q[0]))+1/Math.cos(rad(q[0])))/Math.PI)/2*n);for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)S.add((tx+dx)+'/'+(ty+dy))}o[z]=S.size}return o}""")
        t('przycisk w planerze pobiera mapę z bliska i widoki oddalone (z14, z12, z10, z8)',all(c['tb'].get(str(z),0)>=exp[str(z)] for z in (14,12,10,8)),(c['tb'],exp))
        t('… przejazdy, znaki i światła, pasy, fotoradary, wysokość terenu',c['xs']>=1 and c['ln']>=1 and c['dem']>=1 and all(x in tx for x in ('przejazdy kolejowe','znaki i światła','pasy','fotoradary')),(c,tx))   # komórki już wczytane wokół auta nie są pobierane drugi raz
        t('… i mówi, co jest w telefonie',tx.startswith('Gotowe – trasa jest w telefonie:') and 'kafelków mapy' in tx and 'pasy' in tx,tx)
        # zapisane kafelki z bliska są w pamięci urządzenia
        st=await pg.evaluate("""async()=>{const R=route,n=Math.pow(2,14),S=new Set();for(let d=0;d<=R.len+500;d+=500){const q=routeAt(R,Math.min(d,R.len)),tx=Math.floor((q[1]+180)/360*n),ty=Math.floor((1-Math.log(Math.tan(rad(q[0]))+1/Math.cos(rad(q[0])))/Math.PI)/2*n);S.add(tx+'/'+ty)}
          let ok=0;for(const k of S){const c=await idbGet('tile|14/'+k);if(c&&c.buf)ok++}return {ok,n:S.size}}""")
        t('kafelki trasy (z14) są w pamięci telefonu',st['ok']==st['n'] and st['n']>0,st)
        # przycisk w Ustawieniach – to samo; oba naraz: jedno pobieranie
        await pg.evaluate("()=>{window.__c={tb:{},sg:0,ln:0,cam:0,xs:0,dem:0,ro:0};route.offAt=0;$('dlmap').click();$('dlroute').click()}")
        tx2=await wait_done(pg,'dlast')
        c=await pg.evaluate("window.__c");P('oba przyciski naraz:',tx2,c)
        tx1=await pg.evaluate("$('dlst').textContent")
        t('przycisk w Ustawieniach pobiera to samo; oba naraz – jedno pobieranie, oba pokazują wynik',tx2.startswith('Gotowe – trasa jest w telefonie:') and tx1==tx2 and c['ro']==1 and c['tb'].get('14',0)>=exp['14'],(tx1,tx2,c,exp))
        # samoczynnie: zawsze / przez Wi-Fi / bez Wi-Fi / oszczędzanie danych
        async def auto(mode,conn):
            await pg.evaluate("(a)=>{const e=$('offAuto');e.value=a[0];e.onchange();Object.defineProperty(navigator,'connection',{configurable:true,get:()=>a[1]});window.__c.ro=0}",[mode,conn])
            await pg.evaluate("()=>{try{endNav()}catch(e){}}")
            for k in range(2):await fix(pg,51.1095,17.03,90,0);await pg.wait_for_timeout(300)
            await plan(pg,51.1117,17.0596);await pg.wait_for_timeout(7500)
            return await pg.evaluate("window.__c.ro")
        r1=await auto('always',{'type':'cellular','saveData':False})
        t('„sama, zawsze”: po wyznaczeniu trasy pobiera się w tle',r1==1,r1)
        r2=await auto('wifi',{'type':'wifi','saveData':False})
        t('„sama, przez Wi-Fi” na Wi-Fi: pobiera się',r2==1,r2)
        r3=await auto('wifi',{'type':'cellular','saveData':False})
        t('„sama, przez Wi-Fi” bez Wi-Fi: nie pobiera',r3==0,r3)
        r4=await auto('always',{'type':'cellular','saveData':True})
        t('włączone oszczędzanie danych: nie pobiera samo',r4==0,r4)
        r5=await auto('wifi',None)
        t('przeglądarka nie mówi, jaka to sieć (np. iPhone): przy „przez Wi-Fi” nie pobiera',r5==0,r5)
        ls=await pg.evaluate("localStorage.getItem('offAuto')")
        t('ustawienie zapamiętane',ls is not None and 'wifi' in ls,ls)
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
