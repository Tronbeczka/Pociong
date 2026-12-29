# Wersja 654: „W pobliżu” i „Po drodze” – przełącznik „Ukryj zamknięte” w nagłówku listy: ukrywa miejsca zamknięte według godzin z OSM
# (teraz / w chwili dojazdu), miejsca bez godzin zostają, lista dopełniana dalszymi czynnymi (do 8), liczby na kategoriach i wybrana kategoria
# zostają; gdy nic nie jest zamknięte – bez przełącznika; wszystkie zamknięte – komunikat; czytelność w dzień i w nocy
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v654.html');VER=os.environ.get('VER','wersja 654')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
ROWS="()=>[...document.querySelectorAll('#srchAlong .ls>div .t b')].map(b=>b.textContent)"
ST="""()=>{const x=document.querySelector('#srchAlong b.h button.hs'),on=document.querySelector('#srchAlong .ch button.on'),w=document.querySelector('#srchAlong .ls small.wait');
  return {hs:x?{t:x.textContent,p:x.getAttribute('aria-pressed'),f:document.activeElement===x}:null,on:on?on.dataset.k:null,
    n:Object.fromEntries([...document.querySelectorAll('#srchAlong .ch button')].map(b=>[b.dataset.k,b.querySelector('.n').textContent])),w:w?w.textContent:null,h:(document.querySelector('#srchAlong b.h')||{}).textContent}}"""
CON="""()=>{const k=document.querySelector('#srchAlong b.h button.hs');if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def openS(pg):
    await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(350)
async def chip(pg,k):
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(150)
async def tog(pg):
    await pg.click('#srchAlong b.h button.hs');await pg.wait_for_timeout(200)
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T22:00')
        C='Mo-Sa 08:00-20:00'
        await pg.evaluate(NB,[['pharm','A300',300,'Mo-Fr 08:00-20:00'],['pharm','A600',600,'Mo-Su 08:00-21:00'],['pharm','A900',900],['pharm','A1200',1200,'24/7'],
            ['pharm','A1500',1500,C],['pharm','A1700',1700,C],['pharm','A1900',1900,C],['pharm','A2100',2100,C],['pharm','A2300',2300,C],['pharm','A2600',2600,'Mo-Su 00:00-24:00'],
            ['fuel','F1',500],['fuel','F2',800,'24/7']])
        await openS(pg)
        s=await pg.evaluate(ST)
        t('„W pobliżu” o 22:00: w nagłówku przełącznik „Ukryj zamknięte” (wyłączony)',s['hs'] is not None and s['hs']['t']=='Ukryj zamknięte' and s['hs']['p']=='false' and s['h'].startswith('W pobliżu'),s)
        if not s['hs']:
            await b.close();t.end();return
        await chip(pg,'pharm');r=await pg.evaluate(ROWS)
        t('apteki: 8 najbliższych (także zamknięte)',r==['A300','A600','A900','A1200','A1500','A1700','A1900','A2100'],r)
        await tog(pg);s=await pg.evaluate(ST);r=await pg.evaluate(ROWS)
        t('włączony: zostają czynne i bez godzin, dopełnione dalszą czynną (A2600)',r==['A900','A1200','A2600'],r)
        t('włączony: wciśnięty, kategoria „Apteki” zostaje, liczba 3, fokus na przełączniku',s['hs']['p']=='true' and s['on']=='pharm' and s['n'].get('pharm')=='3' and s['hs']['f'],s)
        c1=await pg.evaluate(CON)
        await chip(pg,'fuel');r=await pg.evaluate(ROWS)
        t('stacje paliw (żadna nie zamknięta) – bez zmian',r==['F1','F2'],r)
        await tog(pg);s=await pg.evaluate(ST);r=await pg.evaluate(ROWS)
        t('wyłączony: stacje dalej wybrane, apteki znów 8',s['hs']['p']=='false' and s['on']=='fuel' and r==['F1','F2'] and s['n'].get('pharm')=='8',(s,r))
        c0=await pg.evaluate(CON)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(200)
        n0=await pg.evaluate(CON);await tog(pg);n1=await pg.evaluate(CON);await tog(pg)
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(200)
        t('czytelność przełącznika (kontrast ≥ 4,5) w dzień i w nocy, wyłączony i wciśnięty',all(x is not None and x>=4.5 for x in (c0,c1,n0,n1)),(c0,c1,n0,n1))
        # wszystkie apteki zamknięte
        await pg.evaluate(NB,[['pharm','Z1',300,C],['pharm','Z2',700,C],['fuel','F1',500]])
        await openS(pg);await tog(pg);await chip(pg,'pharm');s=await pg.evaluate(ST);r=await pg.evaluate(ROWS)
        t('wszystkie apteki zamknięte: pusta lista z komunikatem, liczba 0',r==[] and s['w']=='Brak czynnych teraz – wszystkie w pobliżu są zamknięte (godziny z OpenStreetMap).' and s['n'].get('pharm')=='0',(s,r))
        await openS(pg);s=await pg.evaluate(ST)
        t('po ponownym otwarciu wyszukiwarki przełącznik pamięta stan (wciśnięty)',s['hs'] is not None and s['hs']['p']=='true' and s['n'].get('pharm')=='0',s)
        await tog(pg)
        # w południe nic nie jest zamknięte – bez przełącznika
        await at(pg,'2027-01-11T12:00');await openS(pg);s=await pg.evaluate(ST)
        t('w południe (wszystko czynne, przełącznik wyłączony) – bez przełącznika',s['hs'] is None and s['n'].get('pharm')=='2',s)
        await pg.evaluate("()=>{$('srchX').click()}")
        # „Po drodze” – w chwili dojazdu
        await at(pg,'2027-01-11T12:00')
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel');
          poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja 6 km',oh:'Mo-Su 06:00-22:00'},mk(A+6000,30)));
          poi.push(Object.assign({id:'f2',kind:'fuel',name:'Stacja 9 km',oh:'24/7'},mk(A+9000,30)));
          poi.push(Object.assign({id:'f3',kind:'fuel',name:'Stacja 12 km',oh:'Mo-Su 06:00-22:00'},mk(A+12000,30)));
          poi.push(Object.assign({id:'f4',kind:'fuel',name:'Stacja 15 km'},mk(A+15000,30)));}""")
        await at(pg,'2027-01-11T21:50')
        await openS(pg);s=await pg.evaluate(ST)
        t('„Po drodze” o 21:50 (stacja 12 km zamknięta w chwili dojazdu): przełącznik w nagłówku',s['hs'] is not None and s['hs']['p']=='false' and s['h'].startswith('Po drodze'),s)
        if s['hs']:
            await chip(pg,'fuel');r0=await pg.evaluate(ROWS);await tog(pg);r1=await pg.evaluate(ROWS);s=await pg.evaluate(ST)
            t('włączony: bez stacji 12 km (zamknięta, gdy dojedziemy), z 24/7 i bez godzin; liczba 3',r0==['Stacja 6 km','Stacja 9 km','Stacja 12 km','Stacja 15 km'] and r1==['Stacja 6 km','Stacja 9 km','Stacja 15 km'] and s['on']=='fuel' and s['n'].get('fuel')=='3',(r0,r1,s))
            await tog(pg);r2=await pg.evaluate(ROWS)
            t('wyłączony: znów 4 stacje',r2==r0,r2)
        g=await pg.evaluate("()=>[pdList('fuel').length,pdList('fuel',2).length]")
        t('pdList: domyślnie do 8, z ograniczeniem – mniej',g==[4,2],g)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
