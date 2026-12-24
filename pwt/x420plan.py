# Test „małpy” planera (wersja 420): losowe akcje w planerze – pisanie w polach, wybór podpowiedzi, Enter, ✕ i „Dodaj przystanek”,
# zamiana startu i celu, Dom/Praca/ostatnie, „Unikaj …”, godzina wyjazdu, „Jedź”, zamknięcie, „Wstecz”, polecenia głosowe, jazda –
# po każdym kroku sprawdza niezmienniki: brak błędów JS; podgląd (planPend) tylko przy otwartym planerze; bez trasy – bez kart tras;
# zmienne pól zgodne (pole z punktem ma tekst); od wersji 435 także nowe polecenia głosowe, obrót ekranu, lista przejazdów, klasa „planmap”.
# Użycie: python3 x420plan.py APP [ziarno] [kroki]
import asyncio,sys,random,time,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1;N=int(sys.argv[3]) if len(sys.argv)>3 else 200
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032}]}
GEO="""()=>{geocode=async q=>{await new Promise(r=>setTimeout(r,80+Math.random()*400));if(/xx/.test(q))return [];
  const h=[...q].reduce((a,c)=>a+c.charCodeAt(0),0);return [0,1,2].map(i=>({title:q+' '+(i+1),sub:'Wrocław',label:q+' '+(i+1)+', Wrocław',lat:51.02+((h*7+i*13)%100)/1000,lon:16.8+((h*11+i*17)%300)/1000}))};
  try{xStaticRoute=async P=>{await new Promise(r=>setTimeout(r,Math.random()*600));const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];   // przejazdy na każdej trasie (lista przejazdów, wersja 428)
    return {elements:[.25,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9200+i+Math.round(a[0]*1e4)%1000*10,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':i?'no':'full'}}}),full:true}}}catch(e){}}"""
INV="""()=>{const v=[];const pk=getComputedStyle($('pick')).display!=='none';
  if(window.planPend&&!pk&&!window.planMap)v.push('podgląd przy schowanym planerze');if(window.planMap&&(pk||getComputedStyle($('pkMapBar')).display==='none'))v.push('trasa na mapie bez paska albo z planerem');
  if(!route&&document.querySelector('#altlist .alt'))v.push('karty tras bez trasy');
  if(!!window.planMap!==document.body.classList.contains('planmap'))v.push('klasa planmap niezgodna z trasą na mapie');
  {const x=$('rxList');if(x&&!route&&x.children.length)v.push('lista przejazdów bez trasy')}
  for(const k of ['from','via','via2','via3','to'])if(F[k].pt&&!F[k].el.value.trim())v.push('pole '+k+' z punktem, bez tekstu');
  return v}"""
TXT=['Rynek','Sky','Legnicka','dom','dzia','Oława','xx','ab','Krakowska 12']
VOICE=['jedziemy','jedź do domu','zamknij','pomiń przystanek','dodaj przystanek na stacji','inna trasa','zatrzymaj nawigację','jedź do działki','jedź do Krakowa przez Oławę','start',
  'pokaż trasę na mapie','wróć','mapa','otwórz planer','omijaj przejazdy kolejowe','nie omijaj przejazdów','pokaż całą trasę','wstecz','wróć do planera',
  'jakie przejazdy na trasie','ile do przejazdu','czy będę czekać na przejeździe','kiedy będę na przejeździe',
  'kiedy najlepiej wyjechać','chcę być na 8:00','przyjazd na 23 30',
  'czy zdążymy na 8:00','chcę być jutro na 8:00','o której wyjechać żeby być na 9','wyjazd o 7:30','wyjazd za 20 minut','wyjazd teraz','bez godziny przyjazdu']   # 425, 432, 449, 455, 466, 478, 486, 488, 490, 492
async def main():
    rnd=random.Random(SEED)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(GEO)
        await pg.evaluate("()=>{window.alert=()=>{};window.confirm=()=>true;window.prompt=()=>null}")
        trace=[];seen=0;viol=0;t0=time.time()
        for i in range(N):
            k=rnd.random();act=''
            try:
                vis=await pg.evaluate("()=>getComputedStyle($('pick')).display!=='none'")
                if not vis and k<.7:
                    act='otwórz planer';await pg.evaluate("()=>{showPlanner()}")
                elif k<.25:
                    f=rnd.choice(['to','to','via','from','via2']);tx=rnd.choice(TXT);act=f'pisz {f} „{tx}”'
                    vis2=await pg.evaluate("(f)=>{const e=$(f);return e.getBoundingClientRect().height>0}",f)
                    if vis2:
                        await pg.click('#'+f);await pg.keyboard.press('Control+A');await pg.keyboard.type(tx,delay=3)
                        if rnd.random()<.4:await pg.keyboard.press('Enter');act+=' + Enter'
                elif k<.40:
                    act='wybór podpowiedzi';await pg.wait_for_timeout(rnd.choice([50,400,900]))
                    await pg.evaluate("(i)=>{const L=[...$('sug').children].filter(d=>typeof d.onclick==='function');if(L.length)L[Math.min(i,L.length-1)].click()}",rnd.randint(0,2))
                elif k<.47:
                    act='✕ przystanku';await pg.evaluate("(i)=>{const L=[...document.querySelectorAll('#pick .vx')].filter(b=>b.getBoundingClientRect().height>0);if(L.length)L[i%L.length].click()}",rnd.randint(0,2))
                elif k<.51:
                    act='Dodaj przystanek';await pg.evaluate("()=>{const b=$('addvia');if(b.getBoundingClientRect().height>0)b.click()}")
                elif k<.55:
                    act='zamiana A↔B';await pg.evaluate("()=>$('swapAB').click()")
                elif k<.61:
                    act='przycisk Dom/Praca/ostatni';await pg.evaluate("(i)=>{const L=[...$('chips').children];if(L.length)L[i%L.length].click()}",rnd.randint(0,4))
                elif k<.66:
                    act='Unikaj …';await pg.evaluate("(i)=>{$('more').open=true;const L=['avMw','avToll'];$(L[i%2]).click()}",rnd.randint(0,1))
                elif k<.69:
                    if rnd.random()<.5 or not await pg.evaluate("()=>!!$('arrBy')"):
                        act='godzina wyjazdu';await pg.evaluate("(h)=>{const d=new Date(Date.now()+h*3600000);$('dep').value=h?new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16):'';$('dep').dispatchEvent(new Event('change'))}",rnd.choice([0,0,2]))
                    else:   # od wersji 471: przyjazd na godzinę (także za wcześnie i miniony)
                        act='przyjazd na godzinę';await pg.evaluate("(m)=>{const d=new Date(Date.now()+m*60000);$('arrBy').value=m?new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16):'';$('arrBy').dispatchEvent(new Event('change'))}",rnd.choice([0,10,45,90,-30]))
                elif k<.77:
                    act='Jedź';await pg.evaluate("()=>{const b=$('go');if(getComputedStyle($('pick')).display!=='none')b.click()}")
                elif k<.83:
                    act='zamknij planer';await pg.evaluate("()=>{if(getComputedStyle($('pick')).display!=='none')$('pickx').click()}")
                elif k<.86:
                    act='Wstecz';await pg.evaluate("()=>history.back()")
                elif k<.88:
                    act='trasa na mapie';await pg.evaluate("()=>{const b=$('pkMap');if(b&&getComputedStyle(b).display!=='none'&&getComputedStyle($('pick')).display!=='none')b.click()}")
                elif k<.895:
                    act='mapa: Jedź / Wróć';await pg.evaluate("(i)=>{if(getComputedStyle($('pkMapBar')).display!=='none')$(i?'pkMapGo':'pkMapBack').click()}",rnd.randint(0,1))
                elif k<.93:
                    v=rnd.choice(VOICE);act=f'głos „{v}”';await pg.evaluate("(x)=>window.voiceCmd(x)",v)
                elif k<.94:
                    vp=pg.viewport_size;w,h=(844,390) if vp['width']<vp['height'] else (390,844);act=f'obrót {w}×{h}';await pg.set_viewport_size({'width':w,'height':h})
                elif k<.955:
                    act='lista przejazdów';await pg.evaluate("(i)=>{const d=$('rxDet');if(!d||getComputedStyle($('pick')).display==='none')return;d.open=true;const L=d.querySelectorAll('.rxr');if(L.length&&i)L[i%L.length].click()}",rnd.randint(0,3))
                else:
                    act='GPS';ok=await pg.evaluate("()=>!!route&&!!route.len")
                    if ok:
                        q=await pg.evaluate("(d)=>{const al=(route.along||0)+d;const a=routeAt(route,Math.min(route.len-1,al)),b=routeAt(route,Math.min(route.len,al+12));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",rnd.choice([20,60,150]))
                        await fix(pg,q[0],q[1],q[2],12)
                    else:await fix(pg,51.1079+rnd.uniform(-.002,.002),17.0385+rnd.uniform(-.002,.002),rnd.uniform(0,360),rnd.choice([0,8]))
            except Exception as e:
                act+=' [wyjątek testu: '+str(e)[:70]+']'
            trace.append(f'{i}:{act}')
            await pg.wait_for_timeout(rnd.choice([40,150,400,900]))
            if not pg.url.startswith(ORIGIN):
                P('  wyjście z aplikacji po:',' | '.join(trace[-4:]));await pg.goto(ORIGIN,wait_until='load')
                await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
                await pg.evaluate(GEO);await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=200);continue
            try:
                if await pg.evaluate("()=>!rerouting"):
                    v=await pg.evaluate(INV)
                    if v:viol+=1;P('NIEZMIENNIK:',v,'po:',' | '.join(trace[-5:]))
            except Exception as e:pass
            if len(logs)>seen:
                for L in logs[seen:]:
                    if 'pageerror' in L:P('BŁĄD po:',' | '.join(trace[-6:]));P('   ',L)
                seen=len(logs)
        errs=[l for l in logs if 'pageerror' in l]
        P(f'ziarno {SEED}: kroków {len(trace)}, czas {int(time.time()-t0)} s, błędów JS {len(errs)}, naruszeń niezmienników {viol}')
        await b.close()
asyncio.run(main())
