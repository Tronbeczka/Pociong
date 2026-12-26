# Wersja 594: iPhone z iOS < 18.4 w Safari – bez propozycji dodania do ekranu głównego (trzecie uruchomienie), w instrukcji „Dodaj do ekranu
# głównego” uwaga o gasnącym ekranie i rada, w „Sprawdź telefon przed jazdą” – „Ekran główny”: lepiej zostać w Safari (bez „Jak dodać?”).
# iOS 18.4 – jak dotąd (propozycja, instrukcja bez uwagi, „Jak dodać?”).
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=os.environ.get('APP','/tmp/app/v594.html');VER=os.environ.get('VER','wersja 594')
H.APP=APP
UA17='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
UA184='Mozilla/5.0 (iPhone; CPU iPhone OS 18_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.4 Mobile/15E148 Safari/604.1'
async def run(p,ua):
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',user_agent=ua,
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1','wxMap':'false','runs':'7'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(1500)
    return b,pg,logs
ST="""async()=>{const r={ver:$('ver').textContent};
  window.__ts=[];const ot=evToast;evToast=function(a){window.__ts.push(a);return ot.apply(this,arguments)};
  window.__ds=[];const od=dlg;dlg=function(a){window.__ds.push(a.title+'|'+a.text);return od.apply(this,arguments)};
  try{localStorage.removeItem('pwaAsk')}catch(e){}
  r.ask=window.pwaAskTry();r.ts=window.__ts.slice();try{$('evToast').style.display='none'}catch(e){}
  $('pwaInst').click();await new Promise(x=>setTimeout(x,200));r.ds=window.__ds.slice();try{$('dlgOk').click()}catch(e){}
  await chkPhone();await new Promise(x=>setTimeout(x,300));const d=$('histbox').querySelector('.it.chk[data-k="pwa"]');
  r.pwa=d?{st:d.className,tx:d.querySelector('small').textContent,a:(d.querySelector('.chkA')||{}).textContent||''}:null;$('histbox').style.display='none';return r}"""
async def main():
    t=H.T()
    async with async_playwright() as p:
        b,pg,logs=await run(p,UA17)
        r=await pg.evaluate(ST)
        t('wersja',r['ver']==VER,r['ver'])
        t('iOS 17.5 w Safari: bez propozycji dodania do ekranu głównego (koniec prób)',r['ask'] is True and not any('Dodaj aplikację do ekranu głównego' in x for x in r['ts']),r['ts'])
        d=next((x for x in r['ds'] if x.startswith('Dodaj do ekranu głównego|')),'')
        t('instrukcja „Dodaj do ekranu głównego”: kroki w Safari i uwaga o gasnącym ekranie (iOS 18.4, Blokada automatyczna → Nigdy)',d.startswith('Dodaj do ekranu głównego|W Safari dotknij „Udostępnij”') and 'Uwaga: na iPhonie z systemem starszym niż iOS 18.4' in d and 'Blokada automatyczna → Nigdy' in d,d)
        t('„Sprawdź telefon przed jazdą”: „Ekran główny” – zostać w Safari, bez „Jak dodać?”',bool(r['pwa']) and r['pwa']['tx'].startswith('Na tym iPhonie (system starszy niż iOS 18.4) lepiej zostać w Safari') and r['pwa']['a']=='',r['pwa'])
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iOS 17.5)',not err,err[:3])
        await b.close()
        b,pg,logs=await run(p,UA184)
        r=await pg.evaluate(ST)
        t('iOS 18.4 w Safari: propozycja dodania jak dotąd',r['ask'] is True and any('Dodaj aplikację do ekranu głównego' in x for x in r['ts']),r['ts'])
        d=next((x for x in r['ds'] if x.startswith('Dodaj do ekranu głównego|')),'')
        t('iOS 18.4: instrukcja bez uwagi',d.startswith('Dodaj do ekranu głównego|W Safari dotknij „Udostępnij”') and 'Uwaga' not in d,d)
        t('iOS 18.4: „Ekran główny” – „Dodaj aplikację…” z „Jak dodać?”',bool(r['pwa']) and r['pwa']['tx'].startswith('Dodaj aplikację do ekranu głównego') and r['pwa']['a']=='Jak dodać?',r['pwa'])
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iOS 18.4)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
