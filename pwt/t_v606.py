# Wersja 606: „Sprawdź telefon przed jazdą” – punkt „Dźwięk ostrzeżeń” (po „Alarm o pociągu”): iPhone – tryb cichy wycisza ostrzeżenia,
# inne telefony – głośność multimediów; „Posłuchaj przykładu” uruchamia przykładowe ostrzeżenie; przy wyciszonych komunikatach punktu nie ma
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v606.html');VER=os.environ.get('VER','wersja 606')
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
ROWS="""async()=>{await chkPhone();await new Promise(x=>setTimeout(x,400));const b=$('histbox');
  return {vis:getComputedStyle(b).display!=='none',ks:[...b.querySelectorAll('.it.chk')].map(x=>x.dataset.k),
    snd:(()=>{const d=b.querySelector('.it.chk[data-k="snd"]');return d?{st:[...d.classList].filter(c=>['ok','warn','bad','info'].includes(c))[0],t:d.querySelector('b').textContent,d:d.querySelector('small').textContent,a:(d.querySelector('.chkA')||{}).textContent||''}:null})(),
    s:(b.querySelector('.chkS')||{}).textContent||''}}"""
async def ios(p):
    b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',user_agent=UA,
        geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1','wxMap':'false'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
    pg=await ctx.new_page();logs=[]
    pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
    await pg.goto(H.ORIGIN,wait_until='load')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(1500)
    return b,pg,logs
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        r=await pg.evaluate(ROWS)
        ks=r['ks'];S=r['snd']
        t('punkt „Dźwięk ostrzeżeń” zaraz po „Alarm o pociągu”',r['vis'] and 'snd' in ks and 'al' in ks and ks.index('snd')==ks.index('al')+1,ks)
        t('poza iPhonem: „Ostrzeżenia grają z głośnością multimediów – ustaw ją przed jazdą.” (informacja), przycisk „Posłuchaj przykładu”',
          bool(S) and S['st']=='info' and S['t']=='Dźwięk ostrzeżeń' and S['d']=='Ostrzeżenia grają z głośnością multimediów – ustaw ją przed jazdą.' and S['a']=='Posłuchaj przykładu',S)
        n=await pg.evaluate("()=>chkItems('').filter(x=>x.st==='warn'||x.st==='bad').length")
        t('informacja nie liczy się do „Do sprawdzenia”',(n==0 and r['s']=='Wszystko gotowe do jazdy.') or r['s'].startswith('Do sprawdzenia: %d z '%n),(n,r['s']))
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}")
        if not S:   # (poprzednia wersja – bez punktu: dalsze kroki nie mają sensu)
            await b.close();t.end();return
        await pg.evaluate("()=>{$('histbox').querySelector('.it.chk[data-k=\"snd\"] .chkA').click()}");await pg.wait_for_timeout(700)
        q=await pg.evaluate("()=>({al:getComputedStyle($('alarm')).display,demo:$('alarm').classList.contains('demo'),said:window.__said.slice(),chk:getComputedStyle($('histbox')).display!=='none'&&!!$('histbox').querySelector('.chkS')})")
        t('„Posłuchaj przykładu”: przykładowe ostrzeżenie (alarm „Przykład” i komunikat), lista zostaje pod spodem',q['al']=='flex' and q['demo'] and any(x.startswith('To tylko przykład.') for x in q['said']) and q['chk'],q)
        await pg.evaluate("()=>{$('alOk').click()}");await pg.wait_for_timeout(300)
        r2=await pg.evaluate("()=>{const L=bbSnapshot('test').check||[];return L.filter(x=>x.k==='snd').map(x=>x.st+'|'+x.d)}")
        t('zgłoszenie problemu (wersja 604) – z punktem „Dźwięk ostrzeżeń”',len(r2)==1 and r2[0].startswith('info|Ostrzeżenia grają'),r2)
        await pg.evaluate("()=>{setSndMode('off')}");await pg.wait_for_timeout(200)
        r=await pg.evaluate(ROWS)
        t('komunikaty wyciszone: bez punktu o dźwięku (ostrzega „Alarm o pociągu”)','snd' not in r['ks'] and 'al' in r['ks'],r['ks'])
        await pg.evaluate("()=>{setSndMode('all')}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await ios(p)
        r=await pg.evaluate(ROWS);S=r['snd']
        t('iPhone: „Tryb cichy na iPhonie (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia tej aplikacji – na czas jazdy wyłącz go i ustaw głośność.”',
          bool(S) and S['st']=='info' and S['d']=='Tryb cichy na iPhonie (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia tej aplikacji – na czas jazdy wyłącz go i ustaw głośność.' and S['a']=='Posłuchaj przykładu',S)
        await pg.screenshot(path=f'/tmp/shots/v606_ios_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (iPhone)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
