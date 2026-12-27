# Wersja 607: „Zanim ruszysz” na iPhonie – punkt „Wyłącz tryb cichy.” po „Trzymaj ekran włączony.”; na innych telefonach go nie ma
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v607.html');VER=os.environ.get('VER','wersja 607')
OUT='/tmp/shots/v607';os.makedirs(OUT,exist_ok=True)
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
TXT='Wyłącz tryb cichy. Na iPhonie tryb cichy (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia tej aplikacji.'
ST="""()=>{const I=$('intro'),L=[...I.querySelectorAll('li')].filter(x=>getComputedStyle(x).display!=='none'),ok=$('introOk').getBoundingClientRect(),S=$('introSnd');
  return {intro:getComputedStyle(I).display!=='none',n:L.length,tx:L.map(x=>x.textContent.trim()),snd:!!S&&getComputedStyle(S).display!=='none',ic:!!(S&&S.querySelector('svg')),
    okVis:ok.bottom<=innerHeight+.5&&ok.top>=0&&ok.height>20,ver:$('ver').textContent}}"""
async def run(p,ua,w,h,night=False):
    H.APP=APP
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    o=dict(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    if ua:o['user_agent']=ua
    ctx=await b.new_context(**o)
    await ctx.route('**/*',H.handler)
    L={'autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1','wxMap':'false','ortoOn':'false'}
    await ctx.add_init_script('(()=>{try{const L='+json.dumps(L)+';for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()')
    if night:await ctx.add_init_script("(()=>{try{localStorage.setItem('night','true')}catch(e){}})()")
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(2500)
    return b,pg,logs
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await run(p,None,390,844)
        r=await pg.evaluate(ST)
        t('wersja',r['ver']==VER)
        t('poza iPhonem: „Zanim ruszysz” bez punktu o trybie cichym (6 punktów jak dotąd)',r['intro'] and not r['snd'] and r['n']==6,r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for w,h in ((390,844),(375,667)):
            b,pg,logs=await run(p,UA,w,h)
            r=await pg.evaluate(ST)
            i=next((k for k,x in enumerate(r['tx']) if x.startswith('Trzymaj ekran włączony.')),-1)
            t(f'iPhone {w}×{h}: punkt „Wyłącz tryb cichy.” (z ikoną) zaraz po „Trzymaj ekran włączony.”',r['intro'] and r['snd'] and r['ic'] and r['n']==7 and i>=0 and i+1<len(r['tx']) and r['tx'][i+1]==TXT,r)
            t(f'iPhone {w}×{h}: przycisk „Rozumiem” widoczny',r['okVis'],r)
            await pg.screenshot(path=f'{OUT}/t_ios_{w}_{VER.split()[-1]}.png')
            # przewinięcie listy do nowego punktu – mieści się w karcie
            q=await pg.evaluate("()=>{const S=$('introSnd');if(!S)return null;S.scrollIntoView({block:'nearest'});const U=$('intro').querySelector('ul').getBoundingClientRect(),r=S.getBoundingClientRect();return {in:r.top>=U.top-1&&r.bottom<=U.bottom+1}}")
            t(f'iPhone {w}×{h}: punkt da się przewinąć do widoku w liście',bool(q) and q['in'],q)
            await pg.click('#introOk');await pg.wait_for_timeout(500)
            t(f'iPhone {w}×{h}: „Rozumiem” zamyka okno',not await pg.evaluate("()=>getComputedStyle($('intro')).display!=='none'"))
            await pg.evaluate("()=>{$('about').click()}");await pg.wait_for_timeout(400)
            t(f'iPhone {w}×{h}: „O aplikacji” – punkt nadal widoczny',await pg.evaluate("()=>!!$('introSnd')&&getComputedStyle($('introSnd')).display!=='none'"))
            err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
            await b.close()
        b,pg,logs=await run(p,UA,390,844,night=True)
        await pg.screenshot(path=f'{OUT}/t_ios_night_{VER.split()[-1]}.png')
        r=await pg.evaluate(ST)
        t('iPhone, noc: punkt widoczny',r['snd'],r)
        await b.close()
    t.end()
asyncio.run(main())
