# Test „małpy” wyszukiwarki (wersja 441): losowe akcje – pisanie, wybór podpowiedzi, ulubione (otwarcie, ołówek: nowa nazwa / „Anuluj”,
# ✕ i „Cofnij”), ostatnie cele (✕), Dom/Praca, zamknięcie (✕, „Wstecz”), powrót z podglądu miejsca; po każdym kroku niezmienniki: brak błędów JS,
# lista ulubionych = zapisane ulubione (liczba i nazwy, kolejność), okno nazwy nie zostaje otwarte bez wyszukiwarki.
# Użycie: python3 x441srch.py APP [ziarno] [kroki]
import asyncio,sys,random,time,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1;N=int(sys.argv[3]) if len(sys.argv)>3 else 200
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka, Sobótka'},{'title':'Siłownia','lat':51.1,'lon':17.0,'label':'Legnicka 1, Wrocław'},{'title':'Mama','lat':51.08,'lon':17.06,'label':'Krucza 3, Wrocław'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':16.99},
    'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032},{'label':'Sky Tower, Wrocław','lat':51.0945,'lon':17.019}]}
GEO="""()=>{geocode=async q=>{await new Promise(r=>setTimeout(r,60+Math.random()*300));if(/xx/.test(q))return [];
  const h=[...q].reduce((a,c)=>a+c.charCodeAt(0),0);return [0,1,2].map(i=>({title:q+' '+(i+1),sub:'Wrocław',label:q+' '+(i+1)+', Wrocław',lat:51.02+((h*7+i*13)%100)/1000,lon:16.8+((h*11+i*17)%300)/1000}))}}"""
INV="""()=>{const v=[];const box=getComputedStyle($('srchBox')).display!=='none';
  if(box&&!$('srchSug').children.length){const rows=[...$('srchFavs').querySelectorAll(':scope>div')].filter(d=>d.querySelector('button.fe')).map(d=>d.querySelector('span').textContent);
    const ls=JSON.parse(localStorage.getItem('favs')||'[]').map(f=>f.title);
    if(rows.length&&JSON.stringify(rows)!==JSON.stringify(ls))v.push('lista ulubionych ≠ zapisane: '+JSON.stringify(rows)+' / '+JSON.stringify(ls));
    if(JSON.stringify(favs.map(f=>f.title))!==JSON.stringify(ls))v.push('favs ≠ zapisane')}
  if($('dlg').classList.contains('open')&&$('dlgT').textContent==='Nazwa miejsca'&&!box)v.push('okno nazwy bez wyszukiwarki');
  return v}"""
TXT=['Rynek','Sky','Legnicka','dom','dzia','Oława','xx','ab','mam']
NAMES=['Siłownia','Mama','Działka u mamy','  ','Bardzo długa nazwa miejsca, która ma ponad czterdzieści znaków','Praca 2','Ola']
def P(*a):print(*a,flush=True)
async def main():
    rnd=random.Random(SEED);t0=time.time();viol=0
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(GEO)
        trace=[];seen=0
        for i in range(N):
            k=rnd.random();act=''
            try:
                box=await pg.evaluate("()=>getComputedStyle($('srchBox')).display!=='none'")
                dl=await pg.evaluate("()=>$('dlg').classList.contains('open')")
                if dl:
                    if rnd.random()<.6:
                        nm=rnd.choice(NAMES);act=f'nazwa „{nm.strip()[:12]}”';await pg.fill('#dlgIn',nm);await pg.click('#dlgOk')
                    else:act='okno: Anuluj';await pg.click('#dlgNo')
                elif not box:
                    if k<.7:act='otwórz wyszukiwarkę';await pg.click('#srchfab')
                    elif k<.85:act='Wstecz';await pg.evaluate("()=>history.back()")
                    else:act='z podglądu: wstecz';await pg.evaluate("()=>{const b=$('brwBack');if(b&&getComputedStyle(b).display!=='none')b.click()}")
                elif k<.18:
                    tx=rnd.choice(TXT);act=f'pisz „{tx}”';await pg.fill('#srchIn',tx)
                elif k<.26:
                    act='wyczyść pole';await pg.fill('#srchIn','')
                elif k<.34:
                    act='wybór podpowiedzi';await pg.wait_for_timeout(rnd.choice([100,500]))
                    await pg.evaluate("(i)=>{const L=[...$('srchSug').children].filter(d=>typeof d.onclick==='function');if(L.length)L[i%L.length].click()}",rnd.randint(0,2))
                elif k<.46:
                    act='ołówek';await pg.evaluate("(i)=>{const L=$('srchFavs').querySelectorAll('button.fe');if(L.length)L[i%L.length].click()}",rnd.randint(0,3))
                elif k<.54:
                    act='✕ ulubionego';await pg.evaluate("(i)=>{const L=[...$('srchFavs').querySelectorAll(':scope>div')].filter(d=>d.querySelector('button.fe'));if(L.length){const r=L[i%L.length];const bs=r.querySelectorAll('button');bs[bs.length-1].click()}}",rnd.randint(0,3))
                elif k<.60:
                    act='Cofnij';await pg.evaluate("()=>{const b=[...$('evB').children].find(x=>x.textContent==='Cofnij');if(b&&getComputedStyle($('evToast')).display!=='none')b.click()}")
                elif k<.66:
                    act='✕ ostatniego celu';await pg.evaluate("(i)=>{const L=$('srchRec').querySelectorAll('button');if(L.length)L[i%L.length].click()}",rnd.randint(0,2))
                elif k<.74:
                    act='ulubione / Dom / Praca – podgląd';await pg.evaluate("(i)=>{const L=[...$('srchFavs').querySelectorAll(':scope>div>span')];if(L.length)L[i%L.length].click()}",rnd.randint(0,5))
                elif k<.84:
                    act='zamknij ✕';await pg.click('#srchX')
                elif k<.92:
                    act='Wstecz';await pg.evaluate("()=>history.back()")
                else:
                    act='Enter';await pg.press('#srchIn','Enter')
            except Exception as e:
                act+=' [wyjątek testu: '+str(e)[:70]+']'
            trace.append(f'{i}:{act}')
            await pg.wait_for_timeout(rnd.choice([40,150,400]))
            if not pg.url.startswith(ORIGIN):
                P('  wyjście z aplikacji po:',' | '.join(trace[-4:]));await pg.goto(ORIGIN,wait_until='load')
                await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
                await pg.evaluate(GEO);await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=200);continue
            try:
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
