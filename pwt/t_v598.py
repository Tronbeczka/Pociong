# Wersja 598: iPhone – rada „Blokada automatyczna → Nigdy” z dopiskiem o trybie niskiego zużycia energii (zablokowane na 30 s – wyłączyć na czas
# jazdy): wskazówka przy starcie jazdy (bez Wake Lock i iOS < 18.4 z ekranu głównego), „Sprawdź telefon przed jazdą”, instrukcja dodania do
# ekranu głównego; Android – bez dopisku.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=os.environ.get('APP','/tmp/app/v598.html');VER=os.environ.get('VER','wersja 598')
H.APP=APP
LPM='W trybie niskiego zużycia energii to ustawienie jest zablokowane na 30 s – na czas jazdy wyłącz ten tryb.'
UA17='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
UAAND='Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36'
async def run(p,ua,standalone=False,nowl=False):
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',user_agent=ua,
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1','wxMap':'false','runs':'7'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
    if standalone:await ctx.add_init_script("(()=>{try{Object.defineProperty(navigator,'standalone',{configurable:true,get:()=>true})}catch(e){}})()")
    if nowl:await ctx.add_init_script("(()=>{try{delete Navigator.prototype.wakeLock}catch(e){}})()")
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(1500)
    return b,pg,logs
ST="""async()=>{const r={ver:$('ver').textContent};
  window.__ds=[];const od=dlg;dlg=function(a){window.__ds.push(a.title+'|'+a.text);return od.apply(this,arguments)};
  wlWarned=false;try{localStorage.removeItem('wlInfo')}catch(e){}await wakeOn(true);r.warn=window.__ds.filter(x=>x.startsWith('Ekran może się wygasić'));try{$('dlgOk').click()}catch(e){}
  await chkPhone();await new Promise(x=>setTimeout(x,300));const d=$('histbox').querySelector('.it.chk[data-k="scr"]');r.scr=d?d.querySelector('small').textContent:'';$('histbox').style.display='none';
  window.__ds.length=0;$('pwaInst').click();await new Promise(x=>setTimeout(x,200));r.pwa=window.__ds.filter(x=>x.startsWith('Dodaj do ekranu głównego|'));try{$('dlgOk').click()}catch(e){}
  return r}"""
async def main():
    t=H.T()
    async with async_playwright() as p:
        b,pg,logs=await run(p,UA17,standalone=True)
        r=await pg.evaluate(ST)
        t('wersja',r['ver']==VER,r['ver'])
        t('iOS 17.5 z ekranu głównego: wskazówka przy starcie jazdy z dopiskiem o trybie niskiego zużycia energii',len(r['warn'])==1 and r['warn'][0].endswith('Blokada automatyczna → Nigdy. '+LPM),r['warn'])
        t('iOS 17.5 z ekranu głównego: „Ekran” w liście – z dopiskiem',r['scr'].endswith('Blokada automatyczna → Nigdy. '+LPM),r['scr'])
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iOS 17.5, ekran główny)',not err,err[:3])
        await b.close()
        b,pg,logs=await run(p,UA17,standalone=False,nowl=True)
        r=await pg.evaluate(ST)
        t('iPhone bez Wake Lock (Safari): wskazówka z dopiskiem',len(r['warn'])==1 and r['warn'][0].endswith('Blokada automatyczna → Nigdy. '+LPM),r['warn'])
        t('iPhone bez Wake Lock: „Ekran” w liście – z dopiskiem',r['scr'].endswith('Blokada automatyczna → Nigdy. '+LPM),r['scr'])
        t('iOS 17.5 w Safari: instrukcja dodania do ekranu głównego – z dopiskiem',len(r['pwa'])==1 and r['pwa'][0].endswith('Blokada automatyczna → Nigdy. '+LPM),r['pwa'])
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iOS 17.5, Safari)',not err,err[:3])
        await b.close()
        b,pg,logs=await run(p,UAAND,standalone=False,nowl=True)
        r=await pg.evaluate(ST)
        t('Android bez Wake Lock: rada o wygaszaniu ekranu bez dopisku o iPhonie',len(r['warn'])==1 and 'Wyświetlacz → Wygaszanie ekranu' in r['warn'][0] and LPM not in r['warn'][0] and LPM not in r['scr'],(r['warn'],r['scr']))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Android)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
