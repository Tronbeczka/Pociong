# Wersja 266: „Przed nami” – przy przejeździe godzina przejazdu i „możliwe czekanie – pociąg ok. …”; korki i zamknięcia drogi na liście
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v266.html');VER=os.environ.get('VER','wersja 266')
OUT='/tmp/shots/v266';os.makedirs(OUT,exist_ok=True)
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ROWS="()=>[...document.querySelectorAll('#stepList .slL>div')].filter(r=>r.style.display!=='none').map(r=>({b:r.querySelector('b').textContent,s:[...r.querySelectorAll('small')].filter(x=>x.style.display!=='none').map(x=>x.textContent),d:r.querySelector('.slD').textContent,k:r.querySelector('.slI').className}))"
def km(s):
    m=re.match(r'([\d,]+) (km|m)',s);v=float(m.group(1).replace(',','.'));return v*1000 if m.group(2)=='km' else v
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        A=3000
        pts=await pg.evaluate(PTS,{'from':A,'to':A,'step':20});la,lo,hh=pts[0]
        await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=800)
        await pg.evaluate(FEED,{'pts':await pg.evaluate(PTS,{'from':A,'to':A+60,'step':20}),'dt':1500,'v':14})
        await pg.wait_for_timeout(400)
        # trzy przejazdy: z pociągiem w chwili przejazdu, z pociągiem dużo później, bez wczytanego rozkładu; korki: 1,2 km (dwa kawałki 100 m od siebie) i krótki (pominięty)
        q=await pg.evaluate("""()=>{const al=route.along,mkx=(id,d,o)=>{const p=routeAt(route,al+d);return Object.assign({id,lat:p[0],lon:p[1]},o)};
          route.xs=[mkx('a266',900,{br:'full'}),mkx('b266',2600,{nb:true}),mkx('c266',4200,{li:'yes'})];
          const xal={};for(const c of route.xs)xal[c.id]=routeCross(c).along;
          const eta=id=>nowT()+routeT(route,xal[id])-routeT(route,al);
          window.__eta={a:eta('a266'),b:eta('b266'),c:eta('c266')};
          xDepartures=function(c){if(c.id==='a266')return [{t:window.__eta.a+40,late:0,name:'IC Test → Legnica',live:true}];if(c.id==='b266')return [{t:window.__eta.b+1500,late:0,name:'R Test',live:false}];return null};
          const n=route.pts.length-1,J=new Uint8Array(n);const at=d=>{let i=0;while(i<n-1&&route.cum[i+1]<=al+d)i++;return i};
          for(let i=at(1500);i<at(2000);i++)J[i]=3;for(let i=at(2100);i<at(2700);i++)J[i]=3;for(let i=at(3300);i<at(3380);i++)J[i]=2;for(let i=at(5000);i<at(5600);i++)J[i]=4;
          route.jam=J;
          const hh=t=>new Date(t*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
          return {a:hh(window.__eta.a),b:hh(window.__eta.b),c:hh(window.__eta.c),ta:hh(window.__eta.a+40)}}""")
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(300)
        rows=await pg.evaluate(ROWS)
        q2=await pg.evaluate("()=>{const hh=t=>new Date(t*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),e=id=>{const c=route.xs.find(x=>x.id===id);return hh(nowT()+routeT(route,routeCross(c).along)-routeT(route,route.along))};return {a:e('a266'),b:e('b266'),c:e('c266')}}")
        ok=lambda k,v:v in(q[k],q2[k])   # godzina liczona tuż przed i tuż po otwarciu listy (na granicy minuty mogą się różnić)
        X=[r for r in rows if r['b']=='Przejazd kolejowy'];J=[r for r in rows if r['k']=='slI j']
        t('trzy przejazdy na liście',len(X)==3,rows)
        if len(X)==3:
            sp=lambda r,kt:len(r['s'])>=1 and r['s'][0].startswith(kt+' · ok. ') and r['s'][0][len(kt)+7:]
            t('przejazd 1: „z zaporami · ok. GG:MM” i „możliwe czekanie – pociąg ok. GG:MM”',ok('a',sp(X[0],'z zaporami')) and X[0]['s'][1:]==['możliwe czekanie – pociąg ok. '+q['ta']],(X[0],q,q2))
            t('przejazd 2: pociąg dużo później – bez ostrzeżenia',ok('b',sp(X[1],'bez zapór i świateł')) and len(X[1]['s'])==1,(X[1],q,q2))
            t('przejazd 3: rozkład niewczytany – sama godzina',ok('c',sp(X[2],'ze światłami')) and len(X[2]['s'])==1,(X[2],q,q2))
        jl=[km(r['s'][0].replace('na odcinku ','')) for r in J]
        t('korki: „Korek · na odcinku ok. 1,2 km” (dwa kawałki połączone) i „Droga zamknięta · ok. 600 m”; krótkie utrudnienie pominięte',
          [r['b'] for r in J]==['Korek','Droga zamknięta'] and 1100<=jl[0]<=1300 and 500<=jl[1]<=680 and 1400<=km(J[0]['d'])<=1600,J)
        ds=[km(r['d']) for r in rows]
        t('wszystko po kolei',ds==sorted(ds),[r['b'][:20]+' '+r['d'] for r in rows])
        await pg.screenshot(path=f'{OUT}/t_list.png')
        # w korku: „teraz” i pozostała długość
        pts=await pg.evaluate(PTS,{'from':A+80,'to':A+60+1800,'step':20})
        for k in range(0,len(pts),6):
            await pg.evaluate(FEED,{'pts':pts[k:k+6],'dt':1000,'v':14});await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(2300)
        rows=await pg.evaluate(ROWS);J=[r for r in rows if r['k']=='slI j']
        t('w korku: „teraz”, zostało ok. 900 m',J and J[0]['d']=='teraz' and 800<=km(J[0]['s'][0].replace('na odcinku ',''))<=1000,J[:1])
        X=[r for r in rows if r['b']=='Przejazd kolejowy']
        t('minięty przejazd znika z listy',len(X)==2,[r['b'] for r in rows][:5])
        await b.close()
    t.end()
asyncio.run(main())
