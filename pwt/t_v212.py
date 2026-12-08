# Wersja 212: wskazówka pasa w zapowiedzi manewru („… skręć w lewo. Zajmij jeden z dwóch lewych pasów”), dokładniejsze słowa, osobna wskazówka tylko przy spóźnionych danych.
# APP=/tmp/app/v212.html VER="wersja 212" python3 t_v212.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v212.html');VER=os.environ.get('VER','wersja 212')
CASES=[   # pasy (kierunki), które prowadzą do manewru, strona zjazdu na rondzie -> oczekiwana wskazówka
 (['L','L','S','S'],[1,1,0,0],None,'Proszę zająć jeden z dwóch lewych pasów'),
 (['L','S','S'],[1,0,0],None,'Proszę zająć skrajny lewy pas'),
 (['L','S'],[1,0],None,'Proszę zająć lewy pas'),
 (['L','S','R'],[0,1,0],None,'Proszę zająć środkowy pas'),
 (['L','S','S','R'],[0,1,0,0],None,'Proszę zająć drugi pas od lewej'),
 (['L','S','S','S','R'],[0,1,1,0,0],None,'Proszę zająć jeden ze środkowych pasów'),
 (['L','L','LR'],[0,0,1],None,'Proszę zająć skrajny prawy pas'),
 (['L','S','R','R'],[0,0,1,1],None,'Proszę zająć jeden z dwóch prawych pasów'),
 (['L','L','L','R','R'],[0,0,1,1,1],None,'Proszę zająć jeden z trzech prawych pasów'),
 (['S','R'],[0,1],None,None),            # domyślny prawy pas – bez wskazówki
 (['L','S','SR'],[0,1,1],None,None),
 (['S','S'],[1,1],None,None),            # wszystkie pasy prowadzą dalej
 (['S','S'],[1,1],'L','Proszę zająć lewy pas'),            # rondo, zjazd w lewo – lewy pas
 (['S','S','S'],[1,1,1],'L','Proszę zająć skrajny lewy pas'),
 (['S','S','S'],[1,1,1],'R',None),
 (['L','S','L'],[1,0,1],None,None),      # pasy nie obok siebie – niepewne dane
]
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=None,tilt=50,wait=1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        res=await pg.evaluate("(C)=>C.map(([d,v,side])=>{const w=laneWords({lanes:d.map(x=>new Set(x.split(''))),valid:v.map(Boolean),side});return w?w.full:null})",[[c[0],c[1],c[2]] for c in CASES])
        for c,r in zip(CASES,res):t(f'pasy {"|".join(c[0])} (właściwe {c[1]}{", rondo "+c[2] if c[2] else ""}): {c[3]}',r==c[3],r)
        # jazda trasą z danymi o pasach (jak w teście wersji 205): co i kiedy mówi głos
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push([t,Math.round(nav&&nav.d||0),nav?nav.i:-1]);return o.apply(this,arguments)}}")
        for k in range(4):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(700)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        L=await pg.evaluate("route?route.len:0");d=0.0
        while d<L-20:
            q=await pg.evaluate("(d)=>{if(!route)return null;const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+6));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",d)
            if q is None:break
            await fix(pg,q[0],q[1],q[2],9);await pg.wait_for_timeout(300);d+=9
        sp=await pg.evaluate("window.__sp")
        for x in sp:P('  głos:',x)
        man=[x for x in sp if x[0].startswith('Za ')]
        s5=[x for x in man if 'skręcić w lewo' in x[0].lower() and x[2]==5];s2=[x for x in man if 'skręcić w prawo' in x[0].lower() and x[2]==2]
        t('skręt w lewo (Podwale, 4 pasy, dwa lewe): pas w tej samej zapowiedzi',len(s5)==1 and s5[0][0].endswith('. Proszę zająć jeden z dwóch lewych pasów'),s5 or man)
        t('skręt w prawo (Traugutta, 3 pasy, prawy): pas w tej samej zapowiedzi',len(s2)==1 and s2[0][0].endswith('. Proszę zająć skrajny prawy pas'),s2 or man)
        sep=[x for x in sp if x[0].startswith('Proszę przygotować') or x[0].startswith('Proszę zająć')]
        t('bez osobnej zapowiedzi pasa, gdy dane były na czas',not sep,sep)
        t('każda wskazówka pasa raz',len([x for x in sp if 'zająć' in x[0]])==len(set((x[2]) for x in sp if 'zająć' in x[0])),sp)
        # dane o pasach spóźnione (po zapowiedzi manewru): osobna krótka wskazówka, raz
        r=await pg.evaluate("""()=>{window.__sp=[];const s={type:'turn',mod:'left',off:0,lanes:undefined,laneBusy:true};const st=[{type:'depart',off:0},s,{type:'arrive',off:1}];
          navSaid={1:1};laneUpdate(st,1,220);const a=window.__sp.length;
          s.lanes={lanes:[new Set('L'),new Set('L'),new Set('S'),new Set('S')],valid:[true,true,false,false],need:'L'};s.laneBusy=false;
          laneUpdate(st,1,200);laneUpdate(st,1,190);const b=window.__sp.slice();
          const s2={type:'turn',mod:'left',off:0,lanes:s.lanes};const st2=[{type:'depart',off:0},s2,{type:'arrive',off:1}];navSaid={1:1};window.__sp=[];laneUpdate(st2,1,40);const c=window.__sp.length;
          const s3={type:'turn',mod:'left',off:0,lanes:s.lanes};const st3=[{type:'depart',off:0},s3,{type:'arrive',off:1}];navSaid={};window.__sp=[];laneUpdate(st3,1,250);const e=window.__sp.length;
          return {a,b,c,e}}""")
        t('spóźnione dane o pasach: osobna wskazówka raz',r['a']==0 and len(r['b'])==1 and r['b'][0][0]=='Proszę zająć jeden z dwóch lewych pasów',r)
        t('… ale nie tuż przed manewrem (poniżej 50 m)',r['c']==0,r)
        t('… i nie przed zapowiedzią manewru (wtedy pas jest w zapowiedzi)',r['e']==0,r)
        # krótki tryb mowy i własne nagrania manewrów (nowa trasa – poprzednia skończyła się w celu)
        for k in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(500)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(3500)
        r=await pg.evaluate("""()=>{window.__sp=[];const old=vbose;vbose='short';const L={lanes:[new Set('L'),new Set('S'),new Set('S')],valid:[true,false,false],need:'L'};
          const keep=route;try{route.steps=[{type:'depart',off:0,loc:route.pts[0]},{type:'turn',mod:'left',off:route.along+200,lanes:L,name:''},{type:'arrive',off:route.len}];route.navI=1;navSaid={};navUpdate()}catch(e){return {err:String(e)}}
          vbose=old;const a=window.__sp.slice();
          window.__seq=[];const os=speakSeq;speakSeq=function(p){window.__seq.push(JSON.stringify(p));};const sl=navSlot({type:'turn',mod:'left'});const had=clips[sl];clips[sl]='x';
          route.steps=[{type:'depart',off:0,loc:route.pts[0]},{type:'turn',mod:'left',off:route.along+210,lanes:L,name:''},{type:'arrive',off:route.len}];route.navI=1;navSaid={};spoken={};navUpdate();
          speakSeq=os;if(had===undefined)delete clips[sl];else clips[sl]=had;return {a,seq:window.__seq}}""")
        P('  krótki tryb i nagrania:',r)
        t('krótki tryb mowy: manewr i pas',r.get('a') and r['a'][0][0].endswith('. Proszę zająć skrajny lewy pas') and not r['a'][0][0].startswith('Za '),r)
        t('własne nagrania manewrów: wskazówka pasa na końcu sekwencji',r.get('seq') and '{"tts":"Proszę zająć skrajny lewy pas"}' in r['seq'][0],r)
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
