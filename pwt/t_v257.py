# Wersja 257: MOP-y i punkty poboru opłat na trasie – pasek „co dalej”, mapa, głos przed bramkami, przypomnienie o odpoczynku
import asyncio,sys,os,math,json,re,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v257.html');VER=os.environ.get('VER','wersja 257')
OUT='/tmp/shots/v257';os.makedirs(OUT,exist_ok=True)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        qs=[]
        def onreq(r):
            if 'interpreter' in r.url and r.method=='POST':
                try:qs.append(urllib.parse.unquote_plus(r.post_data or ''))
                except Exception:pass
            elif 'interpreter' in r.url:qs.append(urllib.parse.unquote_plus(r.url))
        pg.on('request',onreq)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        for _ in range(30):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        pq=[x for x in qs if 'charging_station' in x]
        n=0
        if pq:
            m=re.search(r'nwr\(around:140,([^)]*)\)',pq[0]);n=len(m.group(1).split(','))//2 if m else 0
        t('zapytanie: MOP-y, bramki, linia trasy co 1 km',pq and 'rest_area|services' in pq[0] and 'barrier=toll_booth' in pq[0] and n>=20,(n,pq[:1]))
        q=await pg.evaluate("()=>({k:[...new Set(poi.map(x=>x.kind))],mop:poi.filter(x=>x.kind==='mop').map(x=>[x.name,x.svc])})")
        t('MOP-y przy trasie wczytane (stacja obsługi przy Kątach Wrocławskich)',q['mop'] and any(x[1] for x in q['mop']),q)
        # strona drogi: 100 m w prawo – tak, 100 m w lewo – nie
        r=await pg.evaluate("""()=>{const R=route,al=R.along+3000,a=routeAt(R,al),b=routeAt(R,al+20),kx=111195*Math.cos(rad(a[0]));
          const ux=(b[1]-a[1])*kx,uy=(b[0]-a[0])*111195,L=Math.hypot(ux,uy),nx=uy/L,ny=-ux/L;   // w prawo od kierunku jazdy
          const P=s=>({lat:a[0]+s*100*ny/111195,lon:a[1]+s*100*nx/kx});return [poiSide(R,P(1)),poiSide(R,P(-1)),poiSide(R,P(4))]}""")
        t('MOP po prawej stronie – tak; po lewej (druga jezdnia) – nie; 400 m od trasy – nie',r==[True,False,False],r)
        # MOP 5 km przed autem (po prawej) i bramki 1,1 km przed autem – pasek, mapa, głos
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al),b=routeAt(R,al+20),kx=111195*Math.cos(rad(a[0])),ux=(b[1]-a[1])*kx,uy=(b[0]-a[0])*111195,L=Math.hypot(ux,uy);
            return {lat:a[0]+s*(-ux/L)/111195,lon:a[1]+s*(uy/L)/kx}};
          window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)};
          const A=R.along;poi=poi.filter(x=>x.kind!=='mop'&&x.kind!=='toll');poi.push(Object.assign({id:'tm',kind:'mop',svc:true,name:'MOP Test',fee:null,cap:null},mk(A+5000,60)));
          poi.push(Object.assign({id:'tt',kind:'toll',svc:false,name:'',fee:null,cap:null},mk(A+1500,0)))}""")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        A=await pg.evaluate("()=>route.along")
        pts=[at(A+25*i) for i in range(1,12)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':25});await pg.wait_for_timeout(3600)
        sd=await pg.evaluate("()=>window.__said.filter(x=>/poboru/.test(x))")
        t('głos: „Za kilometr punkt poboru opłat.” – raz',len(sd)==1 and sd[0]=='Za kilometr punkt poboru opłat.',sd)
        ch=await pg.evaluate("()=>[...document.querySelectorAll('#nextStrip span')].map(e=>e.textContent)")
        t('pasek „co dalej”: „bramki 1,2 km” i „MOP 4,7 km”',any(re.fullmatch(r'bramki 1,[0-3] km',x) for x in ch) and any(re.fullmatch(r'MOP 4,[5-9] km',x) for x in ch),ch)
        pts=[at(A+275+25*i) for i in range(1,8)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':25})
        sd=await pg.evaluate("()=>window.__said.filter(x=>/poboru/.test(x))")
        t('bliżej bramek – bez drugiej zapowiedzi',len(sd)==1,sd)
        pk=await pg.evaluate("()=>{const a=routeAt(route,route.along+120);poi.push({id:'t2',kind:'toll',lat:a[0],lon:a[1],name:''});const b=routeAt(route,route.along+200);poi.push({id:'t3',kind:'mop',svc:false,lat:b[0],lon:b[1],name:''});const r=placePoi().map(x=>x.kind);poi=poi.filter(x=>x.id!=='t2'&&x.id!=='t3');return r}")
        t('mapa: bramki i MOP przed autem na mapie',('toll' in pk) and ('mop' in pk),pk)
        await pg.screenshot(path=f'{OUT}/t_strip.png')
        # przypomnienie o odpoczynku: najbliższy MOP (nie bramki)
        r=await pg.evaluate("""()=>{const m=poi.find(x=>x.kind==='mop');poi=poi.filter(x=>x.kind!=='parking'&&x.kind!=='fuel'&&x.kind!=='charge');drv.s=7300;drv.said=0;drv.last=Date.now();
          window.__said=[];fatigue({lat:last.lat,lon:last.lon,speed:25});return window.__said.slice()}""")
        t('przypomnienie o odpoczynku: najbliżej „miejsce obsługi podróżnych” (bramki pominięte)',len(r)==1 and 'Najbliżej jest miejsce obsługi podróżnych' in r[0],r)
        # rysunek tabliczki MOP i szlabanu (bez błędów)
        r=await pg.evaluate("()=>{const c=document.createElement('canvas').getContext('2d');c.translate(20,20);poiGfx(c,9,'mop');poiGfx(c,9,'toll');poiGfx(c,9,'fuel');return 1}")
        t('rysunki MOP i bramek bez błędów',r==1,r)
        await b.close()
    t.end()
asyncio.run(main())
