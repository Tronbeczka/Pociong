# Wersja 261: zapowiedzi z wyprzedzeniem przy dużej prędkości (2 km / 1 km), główna zapowiedź wcześniej; w mieście bez zmian
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v261.html');VER=os.environ.get('VER','wersja 261')
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
DST=(51.0300,16.7700)
async def run(p,v,off_name,start_before,t,label):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,*DST)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}};window.__said=[];const o=say;say=function(k,t){window.__said.push([k,t]);return o.apply(this,arguments)}")
    st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,mod:s.mod,name:s.name,off:s.off}))")
    co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co)
    cand=[(s['off']-st[i-1]['off'],i) for i,s in enumerate(st) if s['type']==off_name and i>0]   # manewr z możliwie długim odcinkiem przed nim
    gap,k=max(cand);start_before=min(start_before,int(gap-60))
    S=st[k]['off']
    la,lo,hh=at(S-start_before)
    await goto(pg,la,lo,hd=hh,speed=v,zoom=1,tilt=50,wait=600)
    await pg.evaluate("()=>{window.__said=[]}")
    n=int((start_before-60)/v)
    pts=[at(S-start_before+v*(i+1)) for i in range(n)]
    await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v})
    sd=await pg.evaluate("(k)=>window.__said.filter(x=>x[0].startsWith('n'+k)).map(x=>x[1])",k)
    await b.close()
    return sd
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>[farWords(2140),farWords(1700),farWords(1100),farWords(780),navFarOk({type:'off ramp',mod:'slight right'}),navFarOk({type:'turn',mod:''}),navFarOk({type:'arrive'}),navFarOk({type:'new name',mod:'straight'}),navFarOk({type:'roundabout',mod:'left'})]")
        t('słowa: 2 kilometry, półtora kilometra, kilometr, 800 metrów; zjazd i rondo – tak, prosto / cel / zmiana nazwy – nie',r==['2 kilometry','półtora kilometra','kilometr','800 metrów',True,False,False,False,True],r)
        await b.close()
        # 120 km/h przed zjazdem z A4
        sd=await run(p,33.3,'off ramp',2600,t,'120')
        far=[x for x in sd if x.startswith('Za 2 kilometry')]
        main=[x for x in sd if re.match(r'Za \d+ metrów',x)]
        t('120 km/h: „Za 2 kilometry proszę zjechać zjazdem lekko w prawo, kierunek …” – raz',len(far)==1 and far[0].startswith('Za 2 kilometry proszę zjechać zjazdem lekko w prawo, kierunek '),sd)
        t('120 km/h: główna zapowiedź ok. 400 m przed zjazdem (12 s jazdy)',len(main)==1 and re.match(r'Za (350|400) metrów proszę zjechać zjazdem lekko w prawo',main[0]),sd)
        # 80 km/h – „Za kilometr”, główna 300 m
        sd=await run(p,22.2,'off ramp',1500,t,'80')
        far=[x for x in sd if x.startswith('Za kilometr')]
        main=[x for x in sd if re.match(r'Za \d+ metrów',x)]
        t('80 km/h: „Za kilometr …” i główna zapowiedź 300 m przed zjazdem',len(far)==1 and len(main)==1 and main[0].startswith('Za 300 metrów'),sd)
        # 50 km/h w mieście – jak dotąd: jedna zapowiedź ok. 250 m
        sd=await run(p,13.9,'turn',700,t,'50')
        far=[x for x in sd if 'kilomet' in x]
        main=[x for x in sd if re.match(r'Za \d+ metrów',x)]
        t('50 km/h: bez zapowiedzi z wyprzedzeniem, jedna zapowiedź ok. 300 m przed skrętem',not far and len(main)==1 and re.match(r'Za (250|300) metrów',main[0]),sd)
    t.end()
asyncio.run(main())
