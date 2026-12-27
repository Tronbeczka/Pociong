# Wersja 278: bez „Proszę jechać prosto” przy samej zmianie nazwy drogi (OSRM), następny manewr zapowiadany w porę;
# „Proszę jechać autostradą A4 przez 16 kilometrów.” po manewrze, gdy następny jest daleko
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v278.html');VER=os.environ.get('VER','wersja 278')
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=await pg.evaluate("""()=>({rw:['A4','S8','5','DK94','347','DW347','E40','A4;E40',''].map(roadWord),
          si:[navSilent({type:'new name',mod:'straight'}),navSilent({type:'new name',mod:''}),navSilent({type:'new name',mod:'slight left'}),navSilent({type:'continue',mod:'straight'}),navSilent({type:'turn',mod:'straight'})]})""")
        t('numer drogi słownie: A4, S8, DK, DW; E-drogi pomijane',q['rw']==['autostradą A4','drogą ekspresową S8','drogą krajową numer 5','drogą krajową numer 94','drogą wojewódzką numer 347','drogą wojewódzką numer 347','','autostradą A4',''],q['rw'])
        t('cichy krok: tylko zmiana nazwy na wprost',q['si']==[True,True,False,False,False],q['si'])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push([Math.round((route&&route.along)||0),t]);return o.apply(this,arguments)}}")
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({t:s.type,m:s.mod,o:Math.round(s.off)}))")
        nn=[s for s in st if s['t']=='new name' and s['m'] in('straight','',None)]
        t('trasa testowa ma kroki „zmiana nazwy na wprost”',len(nn)>=2,nn)
        L=await pg.evaluate("()=>route.len");a=20
        while a<L-25 and await pg.evaluate("()=>!!route"):
            v=14 if a<6000 or a>L-5000 else 31
            pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*4),'step':v})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*5
            await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(1000)
        sp=await pg.evaluate("()=>window.__sp");tx=[x[1] for x in sp]
        t('bez „Za … metrów proszę jechać prosto” przy zmianie nazwy drogi',not [x for x in tx if re.match(r'^Za .* proszę jechać prosto',x)],[x for x in tx if 'prosto' in x])
        pr=[x for x in sp if x[1].startswith('Proszę jechać')]
        t('„Proszę jechać prosto przez 6 kilometrów.” za rondem i „Proszę jechać autostradą A4 przez 16 kilometrów.” po wjeździe',
          [x[1] for x in pr]==['Proszę jechać prosto przez 6 kilometrów.','Proszę jechać autostradą A4 przez 16 kilometrów.'],pr)
        nx=[x for x in sp if x[1].startswith('Za 300 metrów proszę skręcić w lewo, a zaraz potem skręcić w prawo')]
        t('skręt za zmianą nazwy drogi zapowiedziany w porę (300 m)',len(nx)==1,[x for x in sp if x[0]>25000])
        t('dojazd: „Jesteśmy na miejscu” (od wersji 605)',any(x.startswith('Jesteśmy na miejscu') for x in tx),tx[-3:])
        await b.close()
    t.end()
asyncio.run(main())
