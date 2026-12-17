# Wersja 267: „Przed nami” – fotoradary, odcinkowe pomiary prędkości i punkty poboru opłat na trasie
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v267.html');VER=os.environ.get('VER','wersja 267')
OUT='/tmp/shots/v267';os.makedirs(OUT,exist_ok=True)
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
        await pg.evaluate("""()=>{camRebuild=function(){};$('camShow').checked=true;const al=route.along;
          const P=d=>routeAt(route,al+d),B=d=>{const a=routeAt(route,al+d-15),b=routeAt(route,al+d+15);return bear(a[0],a[1],b[0],b[1])};
          const side=(d,m)=>{const q=P(d),h=(B(d)+90)*Math.PI/180;return [q[0]+m*Math.cos(h)/111195,q[1]+m*Math.sin(h)/(111195*Math.cos(q[0]*Math.PI/180))]};
          const C=(id,d,o)=>{const q=P(d);return Object.assign({id,lat:q[0],lon:q[1],dir:null,ms:'',avg:false,role:''},o)};
          const off=side(1500,200);
          cams=[C(901,800,{ms:'70'}),C(902,1200,{dir:(B(1200)+180)%360,ms:'50'}),Object.assign(C(903,1500,{ms:'50'}),{lat:off[0],lon:off[1]}),
            C(904,2000,{ms:'60'}),C(905,2030,{ms:'60'}),C(906,3000,{avg:true,role:'from'}),C(907,7000,{avg:true,role:'to'})];
          const f=P(3000),t=P(7000);oppRels=new Map([[77,{id:77,ms:90,from:[{lat:f[0],lon:f[1]}],to:[{lat:t[0],lon:t[1]}]}]]);
          const T1=P(5000),T2=P(5050);poi=poi.filter(o=>o.kind!=='toll').concat([{id:11,kind:'toll',lat:T1[0],lon:T1[1],name:'Bramki Test'},{id:12,kind:'toll',lat:T2[0],lon:T2[1],name:'Bramki Test'}]);
          route.slRA=null}""")
        q=await pg.evaluate("""()=>{const al=route.along,P=d=>routeAt(route,al+d),B=d=>{const a=routeAt(route,al+d-15),b=routeAt(route,al+d+15);return bear(a[0],a[1],b[0],b[1])};
          const side=(d,m)=>{const q=P(d),h=(B(d)+90)*Math.PI/180;return [q[0]+m*Math.cos(h)/111195,q[1]+m*Math.sin(h)/(111195*Math.cos(q[0]*Math.PI/180))]};
          const a=side(1500,200),f=side(1500,6000),o=P(4000);return {near:slNear(route,a[0],a[1]),far:slNear(route,f[0],f[1]),on:slNear(route,o[0],o[1])}}""")
        t('sito komórek: punkt na trasie i 200 m obok – tak, 6 km obok – nie',q=={'near':True,'far':False,'on':True},q)
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(300)
        rows=await pg.evaluate(ROWS)
        C=[r for r in rows if r['k']=='slI cam'];G=[r for r in rows if r['k']=='slI toll']
        t('fotoradar na trasie: „Fotoradar · 70 km/h”, ok. 800 m',len(C)>=1 and C[0]['b']=='Fotoradar' and C[0]['s']==['70 km/h'] and 750<=km(C[0]['d'])<=850,C)
        t('fotoradar w przeciwną stronę i fotoradar 200 m obok trasy – pominięte; dwa obok siebie – jeden wiersz',[ (r['b'],r['s']) for r in C]==[('Fotoradar',['70 km/h']),('Fotoradar',['60 km/h']),('Odcinkowy pomiar prędkości',['90 km/h · na odcinku 4,0 km'])],C)
        t('punkt poboru opłat: jeden wiersz „Punkt poboru opłat · Bramki Test”, ok. 5 km',len(G)==1 and G[0]['s']==['Bramki Test'] and 4900<=km(G[0]['d'])<=5100,G)
        ds=[km(r['d']) for r in rows]
        t('wszystko po kolei',ds==sorted(ds),[r['b'][:20]+' '+r['d'] for r in rows])
        await pg.screenshot(path=f'{OUT}/t_list.png')
        await pg.evaluate("()=>{stepListClose();$('camShow').checked=false;$('mopOn').checked=false;$('banner').click()}");await pg.wait_for_timeout(300)
        rows=await pg.evaluate(ROWS)
        t('wyłączone fotoradary i MOP-y/bramki w ustawieniach – nie ma ich na liście',not [r for r in rows if r['k'] in('slI cam','slI toll')],rows[:6])
        await pg.evaluate("()=>{stepListClose();$('camShow').checked=true;$('mopOn').checked=true}")
        await b.close()
    t.end()
asyncio.run(main())
