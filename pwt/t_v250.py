# Wersja 250: numery dróg i kierunki z drogowskazów we wskazówkach, kierunek w zapowiedzi zjazdu, tabliczka bieżącej drogi, okienko znaku pod górnym paskiem
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v250.html');VER=os.environ.get('VER','wersja 250')
OUT='/tmp/shots/v250';os.makedirs(OUT,exist_ok=True)
def ov(a,b,m=0):return a['x']<b['x']+b['width']-m and a['x']+a['width']-m>b['x'] and a['y']<b['y']+b['height']-m and a['y']+a['height']-m>b['y']
RECT="(id)=>{const e=document.getElementById(id);if(!e)return null;const r=e.getBoundingClientRect();return r.width>0&&r.height>0?{x:r.left,y:r.top,width:r.width,height:r.height}:null}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # 1) funkcje pomocnicze
        r=await pg.evaluate("""()=>{
          const a=stepSign({type:'on ramp',mod:'slight right',name:'',ref:'',dest:'A4, 5, : Jędrzychowice, Lubawka, Jelenia Góra'});
          const b=navStep({type:'turn',mod:'right',name:'Legnicka',ref:'94'},true);
          const c=navStep({type:'new name',mod:'straight',name:'A4;5',ref:'A4;5'},true);
          const d=navStep({type:'turn',mod:'left',name:'DK94',ref:'DK94;E40',dest:'Kraków'},true);
          const e=roadSign('1 Maja','346;347');
          const f=navStep({type:'on ramp',mod:'',name:'',ref:'',dest:''},true);
          return {a,ad:navDir({type:'on ramp',mod:'slight right',name:'',ref:'',dest:'A4, 5, : Jędrzychowice, Lubawka'}),
            ad2:navDir({type:'off ramp',mod:'slight right',name:'',ref:'',dest:'S8'}),ad3:navDir({type:'turn',mod:'right',name:'Legnicka',ref:'94',dest:''}),
            b,c,d,e,f,pw:refsOf('1972D;2050W'),s5:destOf('S5;;;;'),kat:destOf('Katowice'),cls:['A4','S8','94','455','E40','1972D'].map(refCls)}}""")
        t('zjazd: tablice A4 i 5, kierunek – dwie pierwsze miejscowości',r['a']['sh']==['A4','5'] and r['a']['lb']=='Jędrzychowice, Lubawka' and r['a']['ramp'],r['a'])
        t('zapowiedź zjazdu: „, kierunek Jędrzychowice”; sam numer S8; zwykły skręt bez kierunku',r['ad']==', kierunek Jędrzychowice' and r['ad2']==', kierunek S8' and r['ad3']=='',(r['ad'],r['ad2'],r['ad3']))
        t('skręt na drogę krajową: tablica 94 + nazwa, tekst „DK94 Legnicka”',r['b']['sh']==['94'] and r['b']['lb']=='Legnicka' and r['b']['txt']=='Skręć w prawo · DK94 Legnicka' and r['b']['vb']=='Skręć w prawo',r['b'])
        t('numer w miejscu nazwy (A4;5): same tablice, bez powtórzenia',r['c']['sh']==['A4','5'] and r['c']['lb']=='' and r['c']['txt']=='Jedź prosto · A4 DK5',r['c'])
        t('TomTom: DK94/E40 z drogowskazem „Kraków”',r['d']['sh']==['94','E40'] and r['d']['lb']=='Kraków',r['d'])
        t('ulica „1 Maja” zostaje nazwą (drogi wojewódzkie 346, 347)',r['e']=={'nm':'1 Maja','rs':['346','347']},r['e'])
        t('wjazd bez strony: „Skręć na wjazd” bez podwójnej spacji (wersja 285)',r['f']['txt']=='Skręć na wjazd' and r['f']['vb']=='Skręć na wjazd',r['f'])
        t('drogi powiatowe bez tablic; puste pola w numerach; sama miejscowość',r['pw']==[] and r['s5']=={'rs':['S5'],'to':[]} and r['kat']=={'rs':[],'to':['Katowice']},(r['pw'],r['s5'],r['kat']))
        t('klasy tablic: czerwona A/S/krajowa, żółta wojewódzka, zielona E',r['cls']==['rK','rK','rK','rW','rE',''],r['cls'])
        # 2) trasa z wjazdem na A4: baner z tablicami, zapowiedź z kierunkiem
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate("()=>{window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}}")
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            ok=await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)")
            if ok:break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,mod:s.mod,name:s.name,ref:s.ref,dest:s.dest,off:s.off}))")
        k=next((i for i,s in enumerate(st) if s['type']=='on ramp'),None)
        t('trasa ma wjazd na A4 z kierunkami (ref/dest z serwera tras)',k is not None and 'Jędrzychowice' in (st[k]['dest'] or ''),[(s['type'],s['name'],s['ref'],s['dest']) for s in st])
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        if k is not None:
            # na alei Karkonoskiej (droga krajowa 5), 250 m przed wjazdem
            la,lo,hh=at(st[k]['off']-250)
            await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=900)
            await fix(pg,la,lo,hh,14);await pg.wait_for_timeout(700)
            bn=await pg.evaluate("()=>({vb:(document.querySelector('#big .vb')||{}).textContent,sh:[...document.querySelectorAll('#big .st .rsh')].map(e=>[e.textContent,e.className]),st:(document.querySelector('#big .st')||{}).textContent,nav:nav&&nav.i})")
            t('baner: „Skręć lekko w prawo na wjazd” + tablice A4, 5 (wersja 285)',bn['vb']=='Skręć lekko w prawo na wjazd' and [x[0] for x in bn['sh']]==['A4','5'] and all('rK' in x[1] for x in bn['sh']),bn)
            t('baner: kierunek z drogowskazu w dużym napisie',bn['st'] and 'Jędrzychowice, Lubawka' in bn['st'],bn)
            sd=await pg.evaluate("()=>window.__said.slice()")
            t('zapowiedź: „… proszę wjechać lekko w prawo na autostradę A4, kierunek Jędrzychowice” (wersja 285)',any('proszę wjechać lekko w prawo na autostradę A4, kierunek Jędrzychowice' in x for x in sd),sd)
            await pg.screenshot(path=f'{OUT}/t_ramp.png')
            # tabliczka bieżącej drogi: aleja Karkonoska, krajowa 5
            cr=await pg.evaluate("()=>({d:getComputedStyle($('curRoad')).display,sh:[...document.querySelectorAll('#curRoad .rsh')].map(e=>e.textContent),nm:(document.querySelector('#curRoad .crn')||{}).textContent})")
            t('tabliczka: tablica 5 + „aleja Karkonoska”',cr['d']=='flex' and cr['sh']==['5'] and cr['nm']=='aleja Karkonoska',cr)
            R={i:await pg.evaluate(RECT,i) for i in ['curRoad','bar','speed','lim','rfab','attr','lfab']}
            bad=[i for i in ['bar','speed','lim','rfab','attr','lfab'] if R[i] and R['curRoad'] and ov(R['curRoad'],R[i],1)]
            t('tabliczka nad paskiem i podpisem mapy, między prędkością a przyciskami (bez nachodzenia)',R['curRoad'] and not bad and R['curRoad']['y']+R['curRoad']['height']<=R['bar']['y'],(bad,R))
            # na autostradzie: same tablice
            ka=next((i for i,s in enumerate(st) if i>k and s['name']=='A4;5'),None)
            if ka is not None:
                la,lo,hh=at(st[ka]['off']+3000)
                await goto(pg,la,lo,hd=hh,speed=30,zoom=1,tilt=50,wait=900)
                await fix(pg,la,lo,hh,30);await pg.wait_for_timeout(600)
                cr=await pg.evaluate("()=>({d:getComputedStyle($('curRoad')).display,sh:[...document.querySelectorAll('#curRoad .rsh')].map(e=>e.textContent),nm:!!document.querySelector('#curRoad .crn')})")
                t('na A4: tabliczka z samymi numerami A4 i 5',cr['d']=='flex' and cr['sh']==['A4','5'] and cr['nm']==False,cr)
                nx=await pg.evaluate("()=>({st:(document.querySelector('#big .st')||{}).textContent,sh:[...document.querySelectorAll('#big .st .rsh')].map(e=>e.textContent),sub:$('sub').textContent})")
                t('następny manewr – zjazd z A4: kierunek Mietków, Kąty Wrocławskie',nx['st'] and 'Mietków' in nx['st'],nx)
            # karta pociągu i podgląd trasy mają pierwszeństwo
            v=await pg.evaluate("async()=>{const c=$('tcard'),o=c.style.display;c.style.display='flex';crVis();const a=getComputedStyle($('curRoad')).display;c.style.display=o;crVis();const b=getComputedStyle($('curRoad')).display;window.preview=true;crVis();const d=getComputedStyle($('curRoad')).display;window.preview=false;crVis();return [a,b,d,getComputedStyle($('curRoad')).display]}")
            t('tabliczka chowa się przy karcie pociągu i podglądzie trasy',v==['none','flex','none','flex'],v)
        # 3) bez trasy: najbliższa droga zgodna z kierunkiem (aleja Armii Krajowej, krajowa 94)
        await pg.evaluate("()=>{try{clearRoute()}catch(e){}}");await pg.wait_for_timeout(300)
        la,lo,hh,tg=roadpos(51.0833,17.0378,classes=['primary'])
        await goto(pg,la,lo,hd=hh,speed=10,zoom=1,tilt=50,wait=1500)
        for _ in range(3):
            await fix(pg,la,lo,hh,10);await pg.wait_for_timeout(500)
        cr=await pg.evaluate("()=>({d:getComputedStyle($('curRoad')).display,sh:[...document.querySelectorAll('#curRoad .rsh')].map(e=>e.textContent),nm:(document.querySelector('#curRoad .crn')||{}).textContent,route:!!route})")
        t('bez trasy: tabliczka 94 + „aleja Armii Krajowej”',not cr['route'] and cr['d']=='flex' and cr['sh']==['94'] and cr['nm']=='aleja Armii Krajowej',(cr,tg.get('name'),tg.get('ref')))
        await pg.screenshot(path=f'{OUT}/t_free.png')
        # jeden odczyt na innej drodze nie przełącza (dopiero drugi zgodny)
        hy=await pg.evaluate("""()=>{const k0=crK;const o=crInfo;let n=0;crInfo=()=>({k:'X|Inna',g:{nm:'Inna',rs:[]}});
           crUpd({lat:last.lat,lon:last.lon,speed:10});const k1=crK;crUpd({lat:last.lat,lon:last.lon,speed:10});const k2=crK;crInfo=o;return [k0,k1,k2]}""")
        t('bez trasy: inna droga dopiero przy drugim zgodnym odczycie',hy[0]==hy[1] and hy[2]=='X|Inna',hy)
        await b.close()
        # 4) okienko znaku przy drodze: pod górnym paskiem, podgląd skrzyżowania nie nachodzi (pionowo i poziomo)
        for (W,H,nm) in ((390,844,'P'),(844,390,'L')):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
            await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            co,_=osrm_route((51.1079,17.0385),(51.0905,17.0680));cum,at=poly(co)
            la,lo,hh=at(400)
            await goto(pg,la,lo,hd=hh,speed=11,zoom=1,tilt=50,wait=1200)
            await fix(pg,la,lo,hh,11);await pg.wait_for_timeout(900)
            q=await pg.evaluate("()=>({on:$('sig').classList.contains('on'),jp:$('jp').style.display,txt:$('sigt').textContent,top:$('top').getBoundingClientRect().bottom})")
            S=await pg.evaluate(RECT,'sig');J=await pg.evaluate(RECT,'jp');I=await pg.evaluate(RECT,'strip')
            t(f'[{nm}] okienko znaku widoczne razem z podglądem skrzyżowania',q['on'] and q['jp']=='block',q)
            t(f'[{nm}] okienko pod górnym paskiem (baner, pasek informacji)',S and S['y']>=q['top']+4,(S,q['top']))
            t(f'[{nm}] okienko i podgląd skrzyżowania nie nachodzą na siebie',S and J and not ov(S,J),(S,J))
            await pg.screenshot(path=f'{OUT}/t_sig_{nm}.png')
            await b.close()
    print('errLog/logs:',[l for l in logs if 'error' in l.lower()][:3])
    t.end()
asyncio.run(main())
