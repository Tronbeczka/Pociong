# Wersja 568: ekran włączony w czasie jazdy – (A) blokada wygaszania prośbą przy starcie, a gdy system ją zwolni przy widocznej stronie
# w czasie jazdy – prośba ponowiona; (B) przeglądarka bez blokady: przy samoczynnym starcie GPS – nic, przy starcie jazdy – okno ze
# wskazówką (Android: „Wyświetlacz → Wygaszanie ekranu”), w tej samej sesji drugi raz – nic, w następnej sesji – krótki komunikat zamiast
# okna; (C) iPhone: „Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy”; (D) przeglądarka odmawia – jak dotąd bez okna (wpis w dzienniku)
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v568.html');VER=os.environ.get('VER','wersja 568')
FAKE="""(()=>{window.__wl=0;window.__wlS=[];Object.defineProperty(Navigator.prototype,'wakeLock',{configurable:true,get(){return {request:async(t)=>{window.__wl++;if(window.__wlDeny){const e=new Error('denied');e.name='NotAllowedError';throw e}
  const S=new EventTarget();S.released=false;S.type=t;S.release=async()=>{S.released=true;S.dispatchEvent(new Event('release'))};window.__wlS.push(S);return S}}}})})()"""
NONE="(()=>{Object.defineProperty(Navigator.prototype,'wakeLock',{configurable:true,get(){return undefined}})})()"
IOS_UA='Mozilla/5.0 (iPhone; CPU iPhone OS 15_8 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.6 Mobile/15E148 Safari/604.1'
async def ctx_page(p,init,ua=None,ls=None):
    br=await p.chromium.launch()
    kw=dict(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    if ua:kw['user_agent']=ua
    ctx=await br.new_context(**kw)
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
    if ls:await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries(%s))localStorage.setItem(k,v)}catch(e){}})()"%json.dumps(ls))
    await ctx.add_init_script(init)
    pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
    await pg.goto(H.ORIGIN);await pg.wait_for_timeout(2500)
    return br,pg,L
DLG="()=>({open:$('dlg').classList.contains('open'),t:$('dlgT').textContent,p:$('dlgP').textContent,toast:($('evToast').style.display!=='none'?$('evToast').textContent:'')})"
async def main():
    t=T();H.APP=APP
    async with async_playwright() as p:
        # (A) jest blokada – prośba i ponowienie po zwolnieniu przez system
        br,pg,L=await ctx_page(p,FAKE)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        n0=await pg.evaluate("()=>window.__wl")
        t('(A) samoczynny start GPS: prośba o blokadę wygaszania',n0>=1,n0)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(500)
        n1=await pg.evaluate("()=>window.__wl")
        t('(A) start jazdy przy trwającej blokadzie – bez zbędnej nowej prośby',n1==n0,(n0,n1))
        await pg.evaluate("()=>{const S=window.__wlS[window.__wlS.length-1];S.release()}");await pg.wait_for_timeout(1800)
        n2=await pg.evaluate("()=>window.__wl")
        t('(A) system zwolnił blokadę w czasie jazdy (strona widoczna) – prośba ponowiona',n2==n1+1,(n1,n2))
        t('(A) bez okna i bez błędów',not (await pg.evaluate(DLG))['open'] and not L,L[:3])
        await br.close()
        # (B) przeglądarka bez blokady (Android)
        br,pg,L=await ctx_page(p,NONE)
        d0=await pg.evaluate(DLG)
        t('(B) bez blokady: przy samoczynnym starcie GPS – bez okna',not d0['open'],d0)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(600)
        d1=await pg.evaluate(DLG)
        t('(B) start jazdy: okno „Ekran może się wygasić w czasie jazdy” ze wskazówką dla Androida',d1['open'] and d1['t']=='Ekran może się wygasić w czasie jazdy' and d1['p'].startswith('Ta przeglądarka nie potrafi sama utrzymać włączonego ekranu.') and 'Wyświetlacz → Wygaszanie ekranu' in d1['p'] and 'ostrzeżenia o pociągach nie dotrą' in d1['p'],d1)
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(600)
        d2=await pg.evaluate(DLG)
        t('(B) drugi start w tej samej sesji – bez okna i bez komunikatu',not d2['open'] and 'Ekran może się wygasić' not in d2['toast'],d2)
        await pg.reload();await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(600)
        d3=await pg.evaluate(DLG)
        t('(B) następna sesja – krótki komunikat zamiast okna',not d3['open'] and 'Ekran może się wygasić w czasie jazdy' in d3['toast'],d3)
        t('(B) bez błędów strony',not L,L[:3])
        await br.close()
        # (C) iPhone bez blokady
        br,pg,L=await ctx_page(p,NONE,ua=IOS_UA)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(600)
        d=await pg.evaluate(DLG)
        t('(C) iPhone: „Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy”',d['open'] and 'Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy' in d['p'],d)
        await br.close()
        # (D) przeglądarka odmawia
        br,pg,L=await ctx_page(p,FAKE+";window.__wlDeny=1")
        d0=await pg.evaluate(DLG)
        await pg.evaluate("()=>{$('start').click()}");await pg.wait_for_timeout(600)
        d=await pg.evaluate(DLG)
        bb=await pg.evaluate("()=>BB.e.filter(x=>x.k==='ekran').map(x=>x.x)")
        t('(D) odmowa (rzadka, także w przeglądarce bez ekranu): bez okna i bez komunikatu, wpis w dzienniku jazdy',not d0['open'] and not d['open'] and 'Ekran może się wygasić' not in d['toast'] and any('odrzucona: NotAllowedError' in x for x in bb),(d0,d,bb))
        t('(D) bez błędów strony',not L,L[:3])
        await br.close()
    t.end()
asyncio.run(main())
