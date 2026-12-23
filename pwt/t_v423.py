# Wersja 423: trasa na mapie z planera – dopracowanie: prędkościomierz i znak ograniczenia schowane; przyciski po lewej, na wysokości
# prędkościomierza (pion i poziom – w poziomie dotykały mikrofonu), na wąskim ekranie „Wróć” (sięgały przycisku 3D); trasa nad nimi (pion)
# albo obok nich (poziom); dolny pasek od razu z czasem tej trasy; tabliczki drogi schowane, karta pociągu nad przyciskami; po usunięciu
# trasy dolny pasek bez jej opisu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v423.html');VER=os.environ.get('VER','wersja 423')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
RECT="(id)=>{const e=$(id);if(!e)return null;const q=e.getBoundingClientRect();return q.width>0&&q.height>0?[q.left,q.top,q.right,q.bottom]:null}"
ST="()=>({pm:document.body.classList.contains('planmap'),sp:getComputedStyle($('speed')).display,lim:getComputedStyle($('lim')).display,bm:$('bmain').textContent,bs:$('bsub').textContent,cls:$('pkMapBar').className,al:$('pkMapBack').getAttribute('aria-label'),r:!!route,map:!!window.planMap})"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')")
async def open_(p,w,h):
    b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
    ok=await preview(pg)
    await pg.click('#pkMap');await pg.wait_for_timeout(1500)
    return b,pg,logs,ok
YMAX="()=>{let m=-1e9;for(const c of planRoute.r.geometry.coordinates){const q=proj(c[1],c[0]);if(q)m=Math.max(m,q.y)}return m}"
XMIN="()=>{let m=1e9;for(const c of planRoute.r.geometry.coordinates){const q=proj(c[1],c[0]);if(q)m=Math.min(m,q.x)}return m}"
async def main():
    t=T();errs=[]
    async with async_playwright() as p:
        b,pg,logs,ok=await open_(p,390,844)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        st=await pg.evaluate(ST)
        t('trasa na mapie: prędkościomierz i znak ograniczenia schowane',ok and st['map'] and st['pm'] and st['sp']=='none' and st['lim']=='none',(ok,st))
        t('dolny pasek – czas, droga i przyjazd tej trasy (nie „Dotknij, aby wyznaczyć trasę”)','min' in st['bm'] and 'km' in st['bs'] and 'przyjazd' in st['bs'],st)
        bar=await pg.evaluate(RECT,'pkMapBar');rf=await pg.evaluate(RECT,'rfab');bb=await pg.evaluate(RECT,'bar')
        t('pion: przyciski po lewej, nad dolnym paskiem, z dala od przycisków po prawej; pełny napis „Wróć do planera”',
          bool(bar and bb) and bar[0]<30 and bar[3]<=bb[1]-4 and (not rf or bar[2]<rf[0]-8) and 'short' not in st['cls'] and st['al']=='Wróć do planera'
          and (await pg.evaluate("()=>$('pkMapBack').innerText.trim()"))=='Wróć do planera',(bar,rf,bb,st))
        ym=await pg.evaluate(YMAX)
        t('pion: cała trasa nad przyciskami',bool(bar) and ym<bar[1],(ym,bar))
        r=await pg.evaluate("""()=>{const c=$('tcard');c.className='mid';$('tname').textContent='IC 6101';$('tdist').textContent='do przejazdu 2,1 km';c.style.display='flex';$('curRoad').style.display='flex';$('oppBox').style.display='flex';const cr=getComputedStyle($('curRoad')).display+'/'+getComputedStyle($('oppBox')).display;window.fitUI();
           const q=c.getBoundingClientRect(),b=$('pkMapBar').getBoundingClientRect(),o={tb:q.bottom,bt:b.top,cr};$('oppBox').style.display='none';
           c.style.display='none';$('curRoad').style.display='none';window.fitUI();return o}""")
        t('karta pociągu nad przyciskami, tabliczki bieżącej drogi i odcinkowego pomiaru schowane',r['tb']<=r['bt']-4 and r['cr']=='none/none',r)
        await pg.click('#pkMapBack');await pg.wait_for_timeout(500)
        st=await pg.evaluate(ST);tb=await pg.evaluate("()=>{$('tcard').style.display='flex';window.fitUI();const q=$('tcard').getBoundingClientRect(),b=$('bar').getBoundingClientRect();$('tcard').style.display='none';return b.top-q.bottom}")
        t('„Wróć do planera” – prędkościomierz z powrotem, karta pociągu na swoim miejscu',not st['pm'] and st['sp']!='none' and tb<30,(st,tb))
        await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(600)
        st=await pg.evaluate(ST)
        t('planer zamknięty bez ruszania – trasa usunięta, dolny pasek bez jej opisu',not st['r'] and st['bs']=='Dotknij, aby wyznaczyć trasę' and 'min' not in st['bm'],st)
        ok=await preview(pg);await pg.click('#pkMap');await pg.wait_for_timeout(500)
        await pg.evaluate("()=>showPlanner()");await pg.wait_for_timeout(300);st=await pg.evaluate(ST)
        t('planer otwarty inaczej – bez trybu trasy na mapie',ok and not st['pm'] and not st['map'] and st['sp']!='none',st)
        await pg.click('#pkMap');await pg.wait_for_timeout(500);await pg.click('#pkMapGo');await pg.wait_for_timeout(600);st=await pg.evaluate(ST)
        t('„Jedź” – rusza, prędkościomierz z powrotem',st['r'] and not st['pm'] and not st['map'] and st['sp']!='none',st)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(500);st=await pg.evaluate(ST)
        t('„Zakończ” – dolny pasek bez opisu trasy',not st['r'] and st['bs']=='Dotknij, aby wyznaczyć trasę',st)
        errs+=[l for l in logs if 'pageerror' in l]
        await b.close()
        b,pg,logs,ok=await open_(p,320,568)
        bar=await pg.evaluate(RECT,'pkMapBar');rf=await pg.evaluate(RECT,'rfab');st=await pg.evaluate(ST);vis=await pg.evaluate("()=>$('pkMapBack').innerText.trim()")
        t('wąski ekran (320 px): „Wróć” – przyciski nie sięgają przycisków po prawej, nazwa dla czytnika pełna',ok and 'short' in st['cls'] and vis=='Wróć' and bool(bar and rf) and bar[2]<rf[0]-8 and st['al']=='Wróć do planera',(ok,bar,rf,st,vis))
        errs+=[l for l in logs if 'pageerror' in l]
        await b.close()
        b,pg,logs,ok=await open_(p,844,390)
        bar=await pg.evaluate(RECT,'pkMapBar');lf=await pg.evaluate(RECT,'lfab');bb=await pg.evaluate(RECT,'bar');st=await pg.evaluate(ST)
        t('poziom: przyciski po lewej, między przyciskami (mikrofon) a dolnym paskiem – bez stykania',ok and bool(bar and lf and bb) and bar[0]<30 and bar[1]>=lf[3]+6 and bar[3]<=bb[1]-4 and st['sp']=='none',(ok,bar,lf,bb,st))
        xm=await pg.evaluate(XMIN)
        t('poziom: cała trasa obok przycisków',bool(bar) and xm>bar[2],(xm,bar))
        errs+=[l for l in logs if 'pageerror' in l]
        await b.close()
    t('bez błędów strony',not errs,errs[:3])
    t.end()
asyncio.run(main())
