# Wersja 264: lista manewrów „Przed nami” po dotknięciu banera – manewry, przejazdy kolejowe, odległości na bieżąco, „Powtórz wskazówkę”
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v264.html');VER=os.environ.get('VER','wersja 264')
OUT='/tmp/shots/v264';os.makedirs(OUT,exist_ok=True)
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
ROWS="()=>[...document.querySelectorAll('#stepList .slL>div')].filter(r=>r.style.display!=='none').map(r=>({b:r.querySelector('b').textContent,s:(r.querySelector('small')||{}).textContent||'',d:r.querySelector('.slD').textContent,now:r.classList.contains('now'),x:r.querySelector('.slI').classList.contains('x')}))"
def km(s):
    m=re.match(r'([\d,]+) (km|m)',s);v=float(m.group(1).replace(',','.'));return v*1000 if m.group(2)=='km' else v
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>getComputedStyle($('stepList')).display")
        t('bez trasy dotknięcie banera nic nie otwiera',q=='none',q)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co)
        st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,off:s.off}))")
        k=next(i for i,s in enumerate(st) if s['type']=='on ramp')
        A=st[k]['off']-900
        la,lo,hh=at(A)
        await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=800)
        await fix(pg,la,lo,hh,14);await pg.wait_for_timeout(500)
        # przejazd kolejowy bez zapór 500 m przed autem
        await pg.evaluate("()=>{const q=routeAt(route,route.along+500);route.xs=(route.xs||[]).concat([{id:'t264',lat:q[0],lon:q[1],nb:true}])}")
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({d:getComputedStyle($('stepList')).display,h:$('stepList').querySelector('.slH b').textContent})")
        rows=await pg.evaluate(ROWS)
        t('dotknięcie banera: „Przed nami”',q['d']=='flex' and q['h']=='Przed nami',q)
        mr=[r for r in rows if not r['x']]
        t('pierwszy manewr na liście – bieżący (wyróżniony), tylko on',mr and mr[0]['now'] and sum(r['now'] for r in rows)==1,rows[:3])
        xr=[r for r in rows if r['x']]
        t('przejazd kolejowy na liście: „Przejazd kolejowy · bez zapór i świateł”, ok. 500 m',len(xr)>=1 and xr[0]['b']=='Przejazd kolejowy' and xr[0]['s'].startswith('bez zapór i świateł') and 450<=km(xr[0]['d'])<=550,xr)
        ds=[km(r['d']) for r in rows]
        t('pozycje po kolei (coraz dalej), ostatnia – cel',ds==sorted(ds) and rows[-1]['b'].startswith('Cel podróży'),[r['b'][:30]+' '+r['d'] for r in rows])
        sh=[r for r in rows if 'A4' in r['s']]
        t('wjazd na A4 z tablicami w opisie',len(sh)>=1,[r['s'] for r in rows][:6])
        await pg.screenshot(path=f'{OUT}/t_list.png')
        # „Powtórz wskazówkę”
        q=await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){window.__sp.push(t);return o.apply(this,arguments)};[...$('stepList').querySelectorAll('.slH button')][0].click();speak=o;return window.__sp}")
        t('„Powtórz wskazówkę”: „Za … metrów …” jeszcze raz',len(q)==1 and q[0].startswith('Za ') and ('metrów' in q[0] or 'kilomet' in q[0]),q)
        # jazda 100 m – odległości się zmniejszają
        d0=km(rows[0]['d'])
        pts=[at(A+20*i) for i in range(1,6)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':14});await pg.wait_for_timeout(2300)
        rows2=await pg.evaluate(ROWS)
        t('lista na bieżąco: odległość do manewru mniejsza o ok. 100 m',abs((d0-km(rows2[0]['d']))-100)<=30,(rows[0]['d'],rows2[0]['d']))
        await pg.evaluate("()=>[...$('stepList').querySelectorAll('.slH button')][1].click()")
        q=await pg.evaluate("()=>getComputedStyle($('stepList')).display")
        t('zamknięcie',q=='none',q)
        # dotknięcie przejazdu na liście – tablica przejazdu (najbliższe pociągi), lista się zamyka
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>{const r=[...document.querySelectorAll('#stepList .slL>div.x')][0];r.click();return {l:getComputedStyle($('stepList')).display,b:getComputedStyle($('xBoard')).display,h:($('xBoard').querySelector('h3')||{}).textContent||''}}")
        t('dotknięcie przejazdu: tablica przejazdu, lista zamknięta',q['l']=='none' and q['b']!='none' and 'Przejazd kolejowy' in q['h'],q)
        await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        # ostrzeżenie o przejeździe: lista sama się zamyka (nie zasłania banera), a dotknięcie banera z ostrzeżeniem jej nie otwiera
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(200)
        q1=await pg.evaluate("()=>getComputedStyle($('stepList')).display")
        await pg.evaluate("()=>{window.__T=(window.__T||0)+1;setBanner('warn','Przejazd kolejowy','test')}")
        q2=await pg.evaluate("()=>getComputedStyle($('stepList')).display")
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(200)
        q3=await pg.evaluate("()=>getComputedStyle($('stepList')).display")
        t('ostrzeżenie zamyka listę; przy ostrzeżeniu dotknięcie banera jej nie otwiera',(q1,q2,q3)==('flex','none','none'),(q1,q2,q3))
        await b.close()
    t.end()
asyncio.run(main())
