# Wersja 590: iPhone z iOS < 18.4 i aplikacja z ekranu głównego (standalone) – blokada wygaszania ekranu nie działa (WebKit 254545): przy starcie
# jazdy wskazówka (pierwszy raz okno z wyjaśnieniem i radą), w „Sprawdź telefon przed jazdą” – ostrzeżenie w wierszu „Ekran”. Karta Safari
# (bez standalone), iOS 18.4 i Android – bez zmian (bez wskazówki, wiersz „Ekran” ✓).
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=os.environ.get('APP','/tmp/app/v590.html');VER=os.environ.get('VER','wersja 590')
H.APP=APP
UA17='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
UA184='Mozilla/5.0 (iPhone; CPU iPhone OS 18_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
UAAND='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
async def run(p,ua,standalone):
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',user_agent=ua,
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1','wxMap':'false'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
    if standalone:await ctx.add_init_script("(()=>{try{Object.defineProperty(navigator,'standalone',{configurable:true,get:()=>true})}catch(e){}})()")
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(1500)
    return b,pg,logs
ST="""async()=>{const r={ver:$('ver').textContent,broken:typeof wlBroken==='function'?wlBroken():null};
  window.__dlgs=[];const od=dlg;dlg=function(a){if(String(a.title).startsWith('Ekran może się wygasić'))window.__dlgs.push(a.title+'|'+a.text);return od.apply(this,arguments)};
  window.__notes=[];const on=note;note=function(a,b){if(String(a).startsWith('Ekran może się wygasić'))window.__notes.push(a+'|'+b);return on.apply(this,arguments)};   // tylko komunikaty o ekranie (inne mogą przyjść w tym czasie)
  wlWarned=false;await wakeOn(true);r.d1=window.__dlgs.slice();r.n1=window.__notes.slice();
  try{$('dlgOk').click()}catch(e){}
  wlWarned=false;await wakeOn(true);r.n2=window.__notes.slice();r.d2=window.__dlgs.slice();
  wlWarned=false;await wakeOn(false);r.d3=window.__dlgs.length;r.n3=window.__notes.length;
  try{$('dlgOk').click()}catch(e){}
  await chkPhone();await new Promise(x=>setTimeout(x,300));const d=$('histbox').querySelector('.it.chk[data-k="scr"]');
  r.scr=d?{st:d.className,tx:d.querySelector('small').textContent}:null;$('histbox').style.display='none';return r}"""
async def main():
    t=H.T()
    async with async_playwright() as p:
        # 1) iPhone, iOS 17.5, z ekranu głównego
        b,pg,logs=await run(p,UA17,True)
        r=await pg.evaluate(ST)
        t('wersja',r['ver']==VER,r['ver'])
        t('iOS 17.5 z ekranu głównego: blokada wygaszania uznana za niedziałającą',r['broken'] is True,r['broken'])
        d1=r['d1'][0] if r['d1'] else ''
        t('start jazdy (pierwszy raz): okno „Ekran może się wygasić w czasie jazdy” z wyjaśnieniem (iOS 18.4) i radą',len(r['d1'])==1 and d1.startswith('Ekran może się wygasić w czasie jazdy|Na iPhonie z systemem starszym niż iOS 18.4') and 'Zaktualizuj system albo na czas jazdy ustaw: Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy.' in d1,r['d1'])
        t('kolejny start jazdy: krótki komunikat (bez okna)',len(r['d2'])==1 and len(r['n2'])==1 and r['n2'][0].startswith('Ekran może się wygasić w czasie jazdy|Na iPhonie'),(r['d2'],r['n2']))
        t('bez dotknięcia (np. powrót do aplikacji) – bez wskazówki',r['d3']==1 and r['n3']==1,(r['d3'],r['n3']))
        t('„Sprawdź telefon przed jazdą”: „Ekran” – ostrzeżenie z wyjaśnieniem',bool(r['scr']) and 'warn' in r['scr']['st'] and r['scr']['tx'].startswith('Na iPhonie z systemem starszym niż iOS 18.4'),r['scr'])
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iOS 17.5)',not err,err[:3])
        await b.close()
        # 2) iPhone, iOS 17.5, karta Safari; 3) iOS 18.4 z ekranu głównego; 4) Android z ekranu głównego
        for nm,ua,sa in (('iOS 17.5, karta Safari',UA17,False),('iOS 18.4 z ekranu głównego',UA184,True),('Android z ekranu głównego',UAAND,True)):
            b,pg,logs=await run(p,ua,sa)
            r=await pg.evaluate(ST)
            t(nm+': bez wskazówki o ekranie, „Ekran” ✓',r['broken'] is False and not r['d1'] and not r['n1'] and not r['n2'] and bool(r['scr']) and ' ok' in ' '+r['scr']['st'] and r['scr']['tx'].startswith('Nie zgaśnie'),r)
            err=[l for l in logs if 'pageerror' in l];t(nm+': bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
