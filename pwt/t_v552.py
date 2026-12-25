# Wersja 552: odcinki płatne na trasie z danych OSRM (klasa „toll” na skrzyżowaniach) – planer „· odcinki płatne: ok. N km”, znaczek
# „Opłaty” przy trasie (czytelny), głos „czy trasa jest płatna?” (w planerze i w jeździe); trasa bez płatnych odcinków – „nie ma”;
# bez danych o skrzyżowaniach – „Nie mam danych o opłatach…”
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v552.html');VER=os.environ.get('VER','wersja 552')
MODE={'m':'toll'};EXP={}
async def osrm_route(route,request):
    _,osr=H._lazy();j=osr.osrm(request.url)
    if MODE['m']!='none':
        for rt in j.get('routes',[]):
            tot=0
            for leg in rt.get('legs',[]):
                st=leg.get('steps',[]);big=sorted(range(len(st)),key=lambda k:-st[k]['distance'])[:2]
                for k,x in enumerate(st):x['intersections']=[{'classes':['toll']} if (MODE['m']=='toll' and k in big) else {}]
                tot+=(sum(st[k]['distance'] for k in big)/1000 if MODE['m']=='toll' else 0)
            EXP[round(rt['distance'])]=tot
    await route.fulfill(status=200,content_type='application/json',body=json.dumps(j))
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return [x for x in await pg.evaluate("()=>window.__sp.slice()") if not re.match(r'^(Za \d|Proszę |Teraz |Na rondzie|Zaraz )',x)]
def kmw(n):return '1 kilometra' if n==1 else f'{n} kilometrów'
CON="""()=>{const k=document.querySelector('#altlist .tg.toll');if(!k)return null;const c=getComputedStyle(k).color,bg=getComputedStyle(k).backgroundColor;
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*L(a[0])+.7152*L(a[1])+.0722*L(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return {t:k.textContent,c,bg,r:(Math.max(a,b)+.05)/(Math.min(a,b)+.05)}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm_route)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await say(pg,'czy trasa jest płatna')
        t('bez trasy – „Nie ma wyznaczonej trasy”',r==['Nie ma wyznaczonej trasy'],r)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa:')",20000)
        dsel=await pg.evaluate("()=>planRoute.r?Math.round(planRoute.r.distance):null");n=round(EXP.get(dsel,0))
        ri=await pg.evaluate("()=>$('rinfo').textContent")
        t('planer: „· odcinki płatne: ok. N km”',ok and n>=1 and f' · odcinki płatne: ok. {n} km' in ri,(n,ri))
        c=await pg.evaluate(CON)
        t('znaczek „Opłaty” przy trasie, kontrast ≥ 4,5',c is not None and c['t']=='Opłaty' and c['r']>=4.5,c)
        r=await say(pg,'czy są opłaty')
        t('planer – głos: „Na trasie są odcinki płatne – około N kilometrów.”',r==[f'Na trasie są odcinki płatne – około {kmw(n)}.'],(r,n))
        await pg.evaluate("()=>{$('go').click()}")
        ok=await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",15000)
        k=await pg.evaluate("()=>route.tollKm")
        t('w jeździe – trasa zna płatne km',ok and k is not None and round(k)==n,(ok,k,n))
        r=await say(pg,'czy trasa jest płatna')
        t('w jeździe – głos o opłatach',r==[f'Na trasie są odcinki płatne – około {kmw(n)}.'],r)
        await say(pg,'zakończ nawigację',900)
        MODE['m']='free'
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Siechnice',51.035,17.15])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa:')",20000)
        ri=await pg.evaluate("()=>$('rinfo').textContent");r=await say(pg,'czy trasa jest płatna')
        t('trasa bez płatnych odcinków – bez dopisku, „nie ma”',ok and 'odcinki płatne' not in ri and r==['Na trasie nie ma odcinków płatnych.'] and await pg.evaluate("()=>!document.querySelector('#altlist .tg.toll')"),(ri,r))
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(300)
        MODE['m']='none'
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa:')",20000)
        r=await say(pg,'czy trasa jest płatna')
        t('bez danych o skrzyżowaniach – „Nie mam danych o opłatach na tej trasie.”',ok and r==['Nie mam danych o opłatach na tej trasie.'],(ok,r))
        vh=await pg.evaluate("()=>VHELP[VHT.indexOf('Unikanie dróg')].includes('Czy trasa jest płatna?')")
        t('pomoc głosowa – „Czy trasa jest płatna?” w grupie „Unikanie dróg”',vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
