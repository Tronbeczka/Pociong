# Wersja 258: parking przy celu – propozycja przed celem, „Prowadź do parkingu”, po dojechaniu: ile pieszo do celu
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v258.html');VER=os.environ.get('VER','wersja 258')
OUT='/tmp/shots/v258';os.makedirs(OUT,exist_ok=True)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
DST=(51.0300,16.7700)
async def setup(p,home=False,atDest=False):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,*DST)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    for _ in range(30):
        if await pg.evaluate("()=>window._poiR===route"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    # parking 120 m od celu (na północ), bezpłatny, 40 miejsc; dalszy – 400 m
    await pg.evaluate("""(a)=>{poi=poi.filter(x=>x.kind!=='parking');const E=endPt;
      poi.push({id:'p1',kind:'parking',lat:E.lat+120/111195,lon:E.lon,name:'Parking Rynek',fee:'no',cap:'40'});
      poi.push({id:'p2',kind:'parking',lat:E.lat-400/111195,lon:E.lon,name:'',fee:'yes',cap:''});
      if(a.atDest)poi.push({id:'p0',kind:'parking',lat:E.lat+20/111195,lon:E.lon,name:'',fee:null,cap:null});
      if(a.home)places.home={label:'Dom',lat:E.lat,lon:E.lon};
      window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}""",{'home':home,'atDest':atDest})
    return b,pg
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg=await setup(p)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        L=await pg.evaluate("()=>route.len")
        co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co)
        la,lo,hh=at(L-1700)
        await goto(pg,la,lo,hd=hh,speed=12,zoom=1,tilt=50,wait=800)
        pts=[at(L-1700+20*i) for i in range(1,26)]   # do 1,2 km przed celem
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20})
        ev=None
        for _ in range(20):
            ev=await pg.evaluate("()=>{const e=$('evToast');return {d:getComputedStyle(e).display,t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').querySelectorAll('button')].map(x=>x.textContent)}}")
            if ev['d']!='none' and 'Parking' in ev['t1']:break
            await pg.wait_for_timeout(1000)
        t('przed celem: propozycja „Parking przy celu” – najbliższy, 120 m od celu, bezpłatny, 40 miejsc',ev['d']!='none' and 'Parking przy celu' in ev['t1'] and ev['t2']=='Parking Rynek · 120 m od celu · bezpłatny · 40 miejsc' and ev['b']==['Prowadź do parkingu','Nie'],ev)
        await pg.screenshot(path=f'{OUT}/t_offer.png')
        await pg.evaluate("()=>[...$('evB').querySelectorAll('button')][0].click()")
        for _ in range(40):
            ok=await pg.evaluate("()=>!!(pkGoal&&!rerouting&&route&&dist(route.pts[route.pts.length-1][0],route.pts[route.pts.length-1][1],endPt.lat,endPt.lon)<80)")
            if ok:break
            await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>({pk:pkGoal,end:endPt,last:route.pts[route.pts.length-1],said:window.__said.filter(x=>/parking/i.test(x))})")
        t('„Prowadź do parkingu”: nowa trasa do parkingu, cel zapamiętany',ok and q['pk'] and abs(q['end']['lat']-(q['pk']['lat']+120/111195))<1e-6 and 'Prowadzę do parkingu' in q['said'],q)
        # dojazd na parking: koniec nowej trasy
        L2=await pg.evaluate("()=>route.len")
        P2=await pg.evaluate("()=>route.pts.map(x=>[x[0],x[1]])")
        cum2,at2=poly([(x[0],x[1]) for x in P2])
        A2=await pg.evaluate("()=>route.along||0")
        n=int((L2-A2)/20)+3
        pts=[at2(min(L2,A2+20*i)) for i in range(1,n)]   # po nowej trasie aż do parkingu
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':12})
        await pg.wait_for_timeout(600)
        q=await pg.evaluate("()=>({route:!!route,sub:$('sub').textContent,big:$('big').textContent,pk:pkGoal,said:window.__said.filter(x=>/Jesteśmy na parkingu/.test(x))})")
        mm=[re.fullmatch(r'Jesteśmy na parkingu\. Do celu jest około (\d+) metrów pieszo\.',x) for x in q['said']]
        t('na parkingu: „Jesteśmy na parkingu. Do celu jest około … metrów pieszo.” (odległość auta od celu)',not q['route'] and q['pk'] is None and any(m and 20<=int(m.group(1))<=200 for m in mm),q)
        t('baner: „Parking – do celu ok. … m pieszo”',q['sub'].startswith('Parking – do celu ok. ') and 'm pieszo' in q['sub'],q)
        await pg.screenshot(path=f'{OUT}/t_arrive.png')
        await b.close()
        # bez propozycji: cel to dom; sam cel jest parkingiem
        for home,atd,nm in ((True,False,'cel to dom'),(False,True,'cel jest parkingiem')):
            b,pg=await setup(p,home=home,atDest=atd)
            L=await pg.evaluate("()=>route.len")
            co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co)
            la,lo,hh=at(L-1700)
            await goto(pg,la,lo,hd=hh,speed=12,zoom=1,tilt=50,wait=800)
            pts=[at(L-1700+20*i) for i in range(1,26)]
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20})
            await pg.wait_for_timeout(6000)
            ev=await pg.evaluate("()=>({d:getComputedStyle($('evToast')).display,t1:$('evT1').textContent,off:pkOffered})")
            t(f'bez propozycji, gdy {nm}',not (ev['d']!='none' and 'Parking' in ev['t1']),ev)
            await b.close()
    t.end()
asyncio.run(main())
