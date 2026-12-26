# Wersja 576: przeglądarka blokuje zapisywanie danych (dostęp do localStorage rzuca SecurityError – jak Safari z zablokowanymi plikami cookie):
# aplikacja startuje, okno „Zanim ruszysz” pokazuje wyjaśnienie (żółte, dzień i noc), po „Rozumiem” okno znika; przy zwykłej przeglądarce –
# bez wyjaśnienia (pierwsze uruchomienie i ponowne otwarcie okna z ustawień).
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=os.environ.get('APP','/tmp/app/v576.html');VER=os.environ.get('VER','wersja 576')
H.APP=APP
BLOCK="(()=>{const E=()=>{throw new DOMException('The operation is insecure.','SecurityError')};Object.defineProperty(window,'localStorage',{get:E,configurable:true});Object.defineProperty(window,'sessionStorage',{get:E,configurable:true})})()"
async def run(p,blocked,night=False):
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    if blocked:await ctx.add_init_script(BLOCK)
    else:await ctx.add_init_script("(()=>{try{localStorage.setItem('autonight','0')}catch(e){}})()")
    NV='true' if night else 'false'
    await ctx.add_init_script('addEventListener("DOMContentLoaded",()=>{try{if(typeof applyNight==="function"&&night!=='+NV+'){night='+NV+';applyNight()}}catch(e){}})')
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(1500)
    await pg.evaluate("(n)=>{try{if(night!==n){night=n;applyNight()}}catch(e){}}",night)
    await pg.wait_for_timeout(300)
    return b,pg,logs
ST="""()=>{const i=$('intro'),n=document.getElementById('introLs');const r={ver:$('ver').textContent,intro:getComputedStyle(i).display,
  ls:n?{vis:!n.hidden&&getComputedStyle(n).display!=='none'&&n.getBoundingClientRect().height>0,tx:n.textContent,bg:getComputedStyle(n).backgroundColor,c:getComputedStyle(n).color}:null};return r}"""
async def main():
    t=H.T()
    async with async_playwright() as p:
        # 1) zapisywanie zablokowane – dzień
        b,pg,logs=await run(p,True)
        r=await pg.evaluate(ST)
        t('wersja',r['ver']==VER,r['ver'])
        t('aplikacja startuje mimo blokady zapisu, okno „Zanim ruszysz” widoczne',r['intro']=='flex',r)
        tx=(r['ls'] or {}).get('tx','')
        t('w oknie – wyjaśnienie: przeglądarka nie pozwala zapisywać, okno przy każdym uruchomieniu, co zmienić',bool(r['ls']) and r['ls']['vis'] and tx.startswith('Przeglądarka nie pozwala zapisywać danych') and 'znikną po zamknięciu' in tx and 'przy każdym uruchomieniu' in tx and 'Zezwól na pliki cookie' in tx,r['ls'])
        t('wyjaśnienie na żółtym tle (jak ostrzeżenia), ciemny tekst',bool(r['ls']) and r['ls']['bg']=='rgb(255, 243, 212)' and r['ls']['c']=='rgb(107, 67, 0)',r['ls'])
        await pg.screenshot(path=f'/tmp/shots/t576_blok_dzien_{VER.split()[-1]}.png')
        await pg.evaluate("()=>$('introOk').click()");await pg.wait_for_timeout(500)
        r=await pg.evaluate(ST)
        t('„Rozumiem” – okno znika',r['intro']=='none',r)
        t('flaga lsBlocked=true',await pg.evaluate("()=>window.lsBlocked===true"))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (blokada zapisu)',not err,err[:3])
        await b.close()
        # 2) zapisywanie zablokowane – noc
        b,pg,logs=await run(p,True,night=True)
        r=await pg.evaluate(ST)
        t('noc: wyjaśnienie na ciemnożółtym tle, jasny tekst',bool(r['ls']) and r['ls']['vis'] and r['ls']['bg']=='rgb(59, 45, 16)' and r['ls']['c']=='rgb(255, 217, 138)',r['ls'])
        await pg.screenshot(path=f'/tmp/shots/t576_blok_noc_{VER.split()[-1]}.png')
        await b.close()
        # 3) zwykła przeglądarka – pierwsze uruchomienie: okno bez wyjaśnienia
        b,pg,logs=await run(p,False)
        r=await pg.evaluate(ST)
        t('zwykła przeglądarka: okno „Zanim ruszysz” bez wyjaśnienia o zapisie',r['intro']=='flex' and bool(r['ls']) and not r['ls']['vis'],r)
        await pg.evaluate("()=>$('introOk').click()");await pg.wait_for_timeout(300)
        r2=await pg.evaluate("()=>({seen:localStorage.getItem('intro1'),t:localStorage.getItem('lsTest576'),bl:window.lsBlocked})")
        t('zapis działa: „Rozumiem” zapamiętane, bez śladu klucza próbnego, lsBlocked=false',r2=={'seen':'1','t':None,'bl':False},r2)
        await pg.evaluate("()=>{$('about').click()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate(ST)
        t('okno otwarte ponownie z ustawień – też bez wyjaśnienia',r['intro']=='flex' and bool(r['ls']) and not r['ls']['vis'],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (zwykła przeglądarka)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
