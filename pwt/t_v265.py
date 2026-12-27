# Wersja 265: „…, a zaraz potem …” (dwa manewry tuż po sobie w jednej zapowiedzi), strona celu w zapowiedziach dojazdu, głos przy osiągnięciu przystanku
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v265.html');VER=os.environ.get('VER','wersja 265')
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
SPY="()=>{window.__sp=[];if(!window.__spO){window.__spO=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return window.__spO.apply(this,arguments)}}}"
async def drive(pg,a0,a1,step=20,v=14):
    pts=await pg.evaluate(PTS,{'from':a0,'to':a1,'step':step})
    for k in range(0,len(pts),5):
        await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':int(1000*step/v),'v':v});await pg.wait_for_timeout(120)
async def waitroute(pg):
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):return True
        await pg.wait_for_timeout(500)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # --- A: dopowiedzenie dla różnych manewrów (dane syntetyczne) ---
        r=await pg.evaluate("""()=>{const S=(type,mod,off,exit)=>({type,mod,off,exit}),C=(x)=>{const q=navChain(x,1);return q?q.inl+' | '+q.sen:null};
          return {lr:C([S('depart','',0),S('turn','right',500),S('turn','left',600),S('arrive','',900)]),
            far:C([S('depart','',0),S('turn','right',500),S('turn','left',700),S('arrive','',900)]),
            str:C([S('depart','',0),S('turn','right',500),S('new name','straight',560),S('arrive','',900)]),
            rb:C([S('depart','',0),S('turn','right',500),S('roundabout','',600,2),S('arrive','',900)]),
            ex:C([S('depart','',0),S('roundabout','',500,2),S('exit roundabout','',540),S('arrive','',900)]),
            arr:C([S('depart','',0),S('turn','right',500),S('arrive','right',560)]),
            via:C([S('depart','',0),S('turn','right',500),S('arrive','',560),S('turn','left',900),S('arrive','',1500)]),
            fork:C([S('depart','',0),S('turn','right',500),S('fork','slight left',600),S('arrive','',900)]),
            ut:C([S('depart','',0),S('turn','right',500),S('continue','uturn',600),S('arrive','',900)]),
            ramp:C([S('depart','',0),S('turn','right',500),S('on ramp','',600),S('arrive','',900)]),
            last:C([S('depart','',0),S('arrive','',500)])}}""")
        exp={'lr':', a zaraz potem skręcić w lewo | Zaraz potem proszę skręcić w lewo','far':None,'str':None,
             'rb':', a zaraz potem na rondzie zjechać 2. zjazdem | Zaraz potem na rondzie proszę zjechać 2. zjazdem','ex':None,
             'arr':', a zaraz potem dojedziemy do celu | Zaraz potem dojedziemy do celu','via':', a zaraz potem dojedziemy do przystanku | Zaraz potem dojedziemy do przystanku',
             'fork':', a zaraz potem na rozwidleniu trzymać się lewej strony | Zaraz potem na rozwidleniu proszę trzymać się lewej strony',
             'ut':', a zaraz potem zawrócić | Zaraz potem proszę zawrócić','ramp':', a zaraz potem skręcić na wjazd | Zaraz potem proszę skręcić na wjazd','last':None}
        bad={k:(r.get(k),v) for k,v in exp.items() if r.get(k)!=v}
        t('dopowiedzenie: skręt, rondo, rozwidlenie, zawracanie, łącznik, cel, przystanek; nic dla „prosto”, zjazdu z ronda i dalszych manewrów',not bad,bad)
        # --- B: prawdziwa trasa – zapowiedź z dopowiedzeniem ---
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST);t('trasa',await waitroute(pg))
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        q=await pg.evaluate("()=>{const st=route.steps,sil=x=>typeof navSilent==='function'&&navSilent(x);for(let i=2;i<st.length-1;i++){if(sil(st[i])||!navChain(st,i)||st[i].off<=3000)continue;let j=i-1;while(j>0&&sil(st[j]))j--;if(st[i].off-st[j].off>=600)return {i,off:st[i].off,type:st[i].type,mod:st[i].mod,n:st[i+1].type+' '+st[i+1].mod,gap:st[i+1].off-st[i].off}}return null}")   # (wersja 285) bez cichych zmian nazwy drogi (wersja 278) – zapowiadany jest manewr za nimi
        t('na trasie jest para manewrów do 150 m',q is not None,q)
        if q:
            A=q['off']-480
            pts=await pg.evaluate(PTS,{'from':A,'to':A,'step':20})
            la,lo,hh=pts[0]
            await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=800)
            await pg.evaluate(SPY)
            await drive(pg,A,q['off']-200)
            sp=await pg.evaluate("()=>window.__sp")
            ann=[x for x in sp if x.startswith('Za ') and 'metrów' in x]
            t('zapowiedź: „Za … metrów …, a zaraz potem …”',len(ann)>=1 and ', a zaraz potem ' in ann[0],sp)
            rp=await pg.evaluate("()=>navRepeatTxt()")
            t('„Powtórz wskazówkę” – z tym samym dopowiedzeniem',', a zaraz potem ' in rp or 'Zaraz potem' in rp,rp)
            print('   ',ann[:1])
        # --- C: dojazd – strona celu (jedna jazda od 480 m przed celem do końca) ---
        L=await pg.evaluate("()=>{const st=route.steps,n=st.length-1;st[n].mod='right';return {end:st[n].off,prev:st[n-1].off,ptype:st[n-1].type,len:route.len}}")
        print('   ',L)
        A=L['end']-480
        pts=await pg.evaluate(PTS,{'from':A,'to':A,'step':20});la,lo,hh=pts[0]
        await goto(pg,la,lo,hd=hh,speed=12,zoom=1,tilt=50,wait=800)
        await pg.evaluate(SPY)
        await drive(pg,A,L['len']-5,v=10)
        await pg.wait_for_timeout(600)
        sp=await pg.evaluate("()=>window.__sp")
        ar=[x for x in sp if 'dojedziemy do celu' in x and x.startswith('Za ')]
        t('zapowiedź dojazdu: „Za … metrów dojedziemy do celu. Cel będzie po prawej stronie.”',len(ar)>=1 and ar[-1].endswith('dojedziemy do celu. Cel będzie po prawej stronie.'),sp)
        t('na miejscu: „Jesteśmy na miejscu. Cel jest po prawej stronie.” (od wersji 605; dotąd „Dojechaliśmy do celu…”)','Jesteśmy na miejscu. Cel jest po prawej stronie.' in sp,sp)
        await b.close()
        # --- D: przystanek po drodze osiągnięty – głos (osobna strona: czysty stan) ---
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST);t('trasa 2',await waitroute(pg))
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        V=await pg.evaluate("()=>{const a=2500,q=routeAt(route,a);viaList=[{lat:q[0],lon:q[1],name:'Test'}];viaPt=viaList[0];return a}")
        pts=await pg.evaluate(PTS,{'from':V-300,'to':V-300,'step':20});la,lo,hh=pts[0]
        await goto(pg,la,lo,hd=hh,speed=12,zoom=1,tilt=50,wait=800)
        await pg.evaluate(SPY)
        await drive(pg,V-300,V+100,v=12)
        sp=await pg.evaluate("()=>window.__sp");vl=await pg.evaluate("()=>viaList.length")
        t('przystanek: „Jesteśmy przy przystanku. Prowadzę dalej do celu.” (raz; od wersji 605)',sp.count('Jesteśmy przy przystanku. Prowadzę dalej do celu.')==1 and vl==0,(sp,vl))
        await b.close()
    t.end()
asyncio.run(main())
