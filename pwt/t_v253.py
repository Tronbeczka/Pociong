# Wersja 253: odcinkowy pomiar prędkości – średnia prędkość na odcinku, ostrzeżenie, wynik na końcu
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v253.html');VER=os.environ.get('VER','wersja 253')
OUT='/tmp/shots/v253';os.makedirs(OUT,exist_ok=True)
# (bez szacowania pozycji „w tunelu” między odczytami testu – liczyłoby się w czasie rzeczywistym, a odczyty testu mają własny zegar)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        w=await pg.evaluate("()=>[1,2,5,12,22,84,90,101,104,113].map(n=>n+' '+kmhW(n))")
        t('odmiana: 1 kilometr, 2/22/84/104 kilometry, 5/12/90/101/113 kilometrów',w==['1 kilometr','2 kilometry','5 kilometrów','12 kilometrów','22 kilometry','84 kilometry','90 kilometrów','101 kilometrów','104 kilometry','113 kilometrów'],w)
        r=await pg.evaluate("""()=>{const j={elements:[{type:'node',id:1,lat:51,lon:17,tags:{}},{type:'node',id:2,lat:51.02,lon:17,tags:{maxspeed:'100'}},{type:'node',id:3,lat:51.01,lon:17,tags:{highway:'speed_camera'}},
            {type:'relation',id:9,tags:{type:'enforcement',enforcement:'average_speed',maxspeed:'70'},members:[{type:'node',ref:1,role:'from'},{type:'node',ref:2,role:'to'},{type:'node',ref:3,role:'device'}]},
            {type:'relation',id:10,tags:{type:'enforcement',enforcement:'average_speed'},members:[{type:'node',ref:2,role:'from'},{type:'node',ref:1,role:'to'}]},
            {type:'relation',id:11,tags:{type:'enforcement',enforcement:'maxspeed'},members:[{type:'node',ref:3,role:'device'}]}]};
          const o=camParse(j);return {n:o.length,rels:o.rels}}""")
        t('dane: odcinki z początkiem, końcem i ograniczeniem (z relacji, a bez niego z punktów)',r['rels']==[{'id':9,'ms':70,'from':[{'lat':51,'lon':17}],'to':[{'lat':51.02,'lon':17}]},{'id':10,'ms':100,'from':[{'lat':51.02,'lon':17}],'to':[{'lat':51,'lon':17}]}],r)
        # trasa po A4; odcinek 2 km z ograniczeniem 80; jazda 90 km/h (25 m co sekundę)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({name:s.name,off:s.off}))")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        ka=next(s['off'] for s in st if s['name']=='A4;5')
        A=ka+2000;fr=at(A);to=at(A+2000)
        # odcinek w danych fotoradarów (komórka danych – jak z Overpass), żeby kolejne wczytania komórek go nie usuwały
        await pg.evaluate("(a)=>{const L=[];L.rels=[{id:77,ms:80,from:[{lat:a[0][0],lon:a[0][1]}],to:[{lat:a[1][0],lon:a[1][1]}]}];camCells.set('t253',{ok:true,next:0,list:L});camRebuild();window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}",[fr,to])
        la,lo,hh=at(A-150)
        await goto(pg,la,lo,hd=hh,speed=25,zoom=1,tilt=50,wait=800)
        await pg.evaluate("()=>{opp=null;oppEnd=null;dr=null;drOn=false}")   # bez pomiaru rozpoczętego przez szacowanie pozycji w czasie oczekiwania na mapę
        pts=[at(A-150+25*i) for i in range(1,30)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':25});await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>({on:!!opp,d:getComputedStyle($('oppBox')).display,tx:$('oppBox').textContent,hi:$('oppBox').classList.contains('hi'),cr:getComputedStyle($('curRoad')).display,odo:opp&&Math.round(opp.odo)})")
        t('na odcinku: tabliczka OPP ze średnią ok. 90 km/h, ograniczenie 80 – czerwona',q['on'] and q['d']=='flex' and q['hi'] and any(f'śr. {v}' in q['tx'] for v in (88,89,90,91,92)) and '80' in q['tx'],q)
        t('tabliczka OPP zamiast nazwy drogi',q['cr']=='none',q)
        sd=await pg.evaluate("()=>window.__said.slice()")
        t('głos: średnia przekracza ograniczenie',any('Średnia prędkość na odcinku przekracza ograniczenie' in x for x in sd),sd)
        R={i:await pg.evaluate("(id)=>{const r=document.getElementById(id).getBoundingClientRect();return r.width>0?{x:r.left,y:r.top,w:r.width,h:r.height}:null}",i) for i in ['oppBox','bar','speed','rfab']}
        ovl=lambda a,c:a and c and a['x']<c['x']+c['w'] and a['x']+a['w']>c['x'] and a['y']<c['y']+c['h'] and a['y']+a['h']>c['y']
        t('tabliczka nad paskiem dolnym, bez nachodzenia na prędkość i przyciski',R['oppBox'] and not any(ovl(R['oppBox'],R[k]) for k in ('bar','speed','rfab')),R)
        ov2=await pg.evaluate("()=>{const d=$('oppBox').querySelector('.od');return {od:d&&d.textContent,full:d&&d.scrollWidth<=d.clientWidth+1,h:Math.round($('oppBox').getBoundingClientRect().height)}}")
        t('tabliczka OPP w dwóch wierszach: „limit 80 · 1,x km” bez ucinania',ov2['od'] and ov2['od'].startswith('limit 80 · ') and ov2['od'].endswith(' km') and ov2['full'] and ov2['h']<=52,ov2)
        # zapowiedź niższego ograniczenia: mały znak i odległość w jednym wierszu
        ln=await pg.evaluate("()=>{limNext={v:40,t:Date.now(),d:450};limAheadAt=0;limitAhead({lat:last.lat,lon:last.lon,speed:20});const e=$('limn');const r=e.getBoundingClientRect(),L=$('lim').getBoundingClientRect();return {d:e.style.display,ls:(e.querySelector('.ls')||{}).textContent,tx:e.textContent,h:Math.round(r.height),cy:Math.round(r.top+r.height/2),lcy:Math.round(L.top+L.height/2),right:r.left>=L.right}}")
        t('zapowiedź ograniczenia: znak 40 i „za 450 m” w jednym wierszu, obok znaku limitu',ln['d']=='block' and ln['ls']=='40' and ln['tx']=='40za 450 m' and ln['h']<=32 and ln['right'],ln)
        await pg.screenshot(path=f'{OUT}/t_opp.png')
        # dalej wolniej (20 m/s = 72 km/h) do końca odcinka i za nim
        pts=[at(A-150+25*29+20*i) for i in range(1,80)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});await pg.wait_for_timeout(400)
        q=await pg.evaluate("()=>({on:!!opp,end:oppEnd,tx:$('oppBox').textContent,d:getComputedStyle($('oppBox')).display})")
        sd=await pg.evaluate("()=>window.__said.slice()")
        ends=[x for x in sd if 'Koniec odcinkowego pomiaru prędkości' in x]
        t('koniec odcinka: wynik głosem (średnia ok. 80 km/h, odmiana)',len(ends)==1 and any(f'Średnia prędkość: {v} kilometrów na godzinę' in ends[0] for v in range(76,85)),sd)
        t('koniec odcinka: tabliczka z wynikiem',not q['on'] and q['end'] and q['d']=='flex' and 'koniec' in q['tx'],q)
        await pg.screenshot(path=f'{OUT}/t_opp_end.png')
        await pg.wait_for_timeout(8600)
        await pg.evaluate("()=>{try{window.fitUI()}catch(e){}}");await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({d:getComputedStyle($('oppBox')).display,cr:getComputedStyle($('curRoad')).display})")
        t('po chwili tabliczka wyniku znika, wraca nazwa drogi',q['d']=='none' and q['cr']=='flex',q)
        # jazda w przeciwną stronę (od końca do początku) – bez pomiaru
        await pg.evaluate("(a)=>{const L=[];L.rels=[{id:78,ms:80,from:[{lat:a[1][0],lon:a[1][1]}],to:[{lat:a[0][0],lon:a[0][1]}]}];camCells.set('t253',{ok:true,next:0,list:L});camRebuild();opp=null;oppEnd=null}",[at(A+2500),at(A+4000)])
        pts=[at(A+3900+25*i) for i in range(1,12)]
        await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':25})
        q=await pg.evaluate("()=>!!opp")
        t('punkt końca odcinka za nami – pomiar się nie zaczyna',not q,q)
        await b.close()
    t.end()
asyncio.run(main())
