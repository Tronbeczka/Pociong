# Wersja 254: punkty orientacyjne przy skrętach („Na światłach skręć…”, „Za przejazdem skręć…”), długi czasownik na banerze w dwóch wierszach
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v254.html');VER=os.environ.get('VER','wersja 254')
OUT='/tmp/shots/v254';os.makedirs(OUT,exist_ok=True)
DST=(51.0990,17.0250)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}")
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>2)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,mod:s.mod,name:s.name,off:s.off}))")
        co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co)
        k=next((i for i,s in enumerate(st) if s['type']=='turn' and s['mod']=='right' and s['name']=='Podwale'),None)
        t('trasa: skręt w prawo w Podwale (skrzyżowanie ze światłami)',k is not None,st)
        la,lo,hh=at(st[k]['off']-250)
        await goto(pg,la,lo,hd=hh,speed=11,zoom=1,tilt=50,wait=1200)
        for _ in range(12):
            await fix(pg,la,lo,hh,11);await pg.wait_for_timeout(500)
            if await pg.evaluate("(k)=>route.steps[k].mk==='lights'",k):break
        q=await pg.evaluate("(k)=>({mk:route.steps[k].mk,n:nav&&nav.i,vb:(document.querySelector('#big .vb')||{}).textContent,st:(document.querySelector('#big .st')||{}).textContent})",k)
        t('światła przy skrzyżowaniu: „Na światłach skręć w prawo” · Podwale',q['mk']=='lights' and q['n']==k and q['vb']=='Na światłach skręć w prawo' and q['st']=='Podwale',q)
        sd=await pg.evaluate("()=>window.__said.slice()")
        t('zapowiedź: „Za 250 metrów, na światłach, proszę skręcić w prawo”',any(x.startswith('Za 250 metrów, na światłach, proszę skręcić w prawo') for x in sd),sd)
        await pg.screenshot(path=f'{OUT}/t_lights.png')
        # przejazd kolejowy 60 m przed skrętem w lewo (bez świateł) – „Za przejazdem skręć w lewo”
        k2=next((i for i,s in enumerate(st) if i>k and s['type']=='turn' and s['mod']=='left'),None)
        t('trasa: dalej skręt w lewo',k2 is not None,st)
        await pg.evaluate("""(a)=>{const k=a[0];route.steps[k].mk=undefined;window.__sg=signs;signs=Object.assign({},signs,{lights:[]});
            const q=routeAt(route,route.steps[k].off-60);route.xs=(route.xs||[]).concat([{id:'t254',lat:q[0],lon:q[1]}]);
            const q2=routeAt(route,route.steps[k].off-400);route.xs.push({id:'t254b',lat:q2[0],lon:q2[1]})}""",[k2])
        la,lo,hh=at(st[k2]['off']-250)
        await goto(pg,la,lo,hd=hh,speed=11,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{signs=Object.assign({},signs,{lights:[]})}")
        await fix(pg,la,lo,hh,11);await pg.wait_for_timeout(500)
        q=await pg.evaluate("(k)=>({mk:route.steps[k].mk,n:nav&&nav.i,vb:(document.querySelector('#big .vb')||{}).textContent,cls:(document.querySelector('#big .vb')||{}).className})",k2)
        t('przejazd przed skrętem: „Za przejazdem skręć w lewo” (dwa wiersze, bez ucinania)',q['mk']=='rail' and q['n']==k2 and q['vb']=='Za przejazdem skręć w lewo' and 'lg' in q['cls'],q)
        sd=await pg.evaluate("()=>window.__said.slice()")
        t('zapowiedź: „…, tuż za przejazdem kolejowym, proszę skręcić w lewo”',any(', tuż za przejazdem kolejowym, proszę skręcić w lewo' in x for x in sd),sd)
        await pg.screenshot(path=f'{OUT}/t_rail.png')
        # bez punktu orientacyjnego: lekki skręt; przejazd za autem albo daleko przed skrętem
        r=await pg.evaluate("""(a)=>{const k=a[0],s=route.steps[k],off=s.off;
          const L=routeAt(route,off);const sg0=signs;signs=Object.assign({},signs,{lights:[{lat:L[0],lon:L[1]}]});
          const r1=navMark({type:'turn',mod:'slight right',off}),r2=navMark({type:'roundabout',mod:'right',off}),r3=navMark({type:'turn',mod:'right',off});
          signs=Object.assign({},sg0,{lights:[]});const xs=route.xs;route.xs=[];const qa=routeAt(route,route.along-30);route.xs=[{id:'b1',lat:qa[0],lon:qa[1]}];
          const r4=navMark({type:'turn',mod:'right',off:route.along+50});const qb=routeAt(route,route.along+20);route.xs=[{id:'b2',lat:qb[0],lon:qb[1]}];const r5=navMark({type:'turn',mod:'right',off:route.along+80});route.xs=xs;signs=window.__sg;return [r1,r2,r3,r4,r5]}""",[k2])
        t('bez punktu orientacyjnego: lekki skręt, rondo, przejazd już za autem; światła przy skręcie – tak; przejazd 60 m przed skrętem (jeszcze przed autem) – tak',r==['','','lights','','rail'],r)
        # długi czasownik na banerze: dwa wiersze, mieści się w całości
        r=await pg.evaluate("""()=>{bigNav({vb:'Wjedź na zjazd lekko w prawo',sh:['A4'],lb:'Katowice'});const v=document.querySelector('#big .vb');
          const o={cls:v.className,ws:getComputedStyle(v).whiteSpace,fits:v.scrollHeight<=v.clientHeight+1&&v.scrollWidth<=v.clientWidth+1,h:Math.round(v.getBoundingClientRect().height)};
          bigNav({vb:'Skręć w prawo',sh:[],lb:'Podwale'});const w=document.querySelector('#big .vb');o.short=w.className;return o}""")
        t('długi czasownik: dwa wiersze (bez wielokropka), krótki – jak dotąd',r['cls']=='vb lg' and r['ws']=='normal' and r['fits'] and r['short']=='vb',r)
        await b.close()
    t.end()
asyncio.run(main())
