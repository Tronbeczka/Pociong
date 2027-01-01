# Wersja 728: jazda z przyczepą – Ustawienia → Samochód: „Jazda z przyczepą – limity prędkości dla zestawu” (domyślnie wyłączona; „Zestaw cięższy niż 3,5 t”
# widać po włączeniu; zapis w pamięci); znak: Polska – autostrada 140 / ekspresowa 120 / dwujezdniowa z 2 pasami 100 → 80, zwykła 90 → 70, 50 i 60 bez zmian,
# autostrada bez tagu → 80, jezdnia jednokierunkowa bez liczby pasów → 70, ekspresowa bez limitu w danych → 80 na szaro; Niemcy – autostrada bez limitu → 80
# (znak pewny), krajowa 100 → 80; Austria – zestaw do 3,5 t 100/100/80, cięższy 80/80/70; Włochy 80/70/70; Chorwacja 90/80/80; Kosowo i Wielka Brytania
# (bez danych) – limit dla samochodu na szaro; znaczek przyczepy; bez przyczepy – jak dotąd; upomnienie głosem według limitu zestawu (70 przy 85 km/h),
# na szaro – bez upomnienia; zapowiedź (limAt) z limitem zestawu; planer – wiersz „Z przyczepą:” (Czechy, Austria; Holandia – bez danych, od 730 – 80/90),
# przełączenie przy otwartym planerze odświeża ramkę; przypomnienie przed granicą „Limity z przyczepą: …” nie jest ucięte (320×568)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v728.html');VER=os.environ.get('VER','wersja 728')
OUT='/tmp/shots/v728';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
SIGN="""(a)=>{const [cLat,cLon,ways,kmh]=a;if(!vec||!vecData)return 'brak mapy wektorowej';
  const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
  vecData=Object.assign(vecData,{lat:cLat,lon:cLon,P:{},B:[],SP:buildSP({elements:ways.map((w,i)=>({type:'way',id:i+1,tags:w,geometry:g(cLat,cLon+i*0.02)}))},cLat,cLon)});
  lastH=0;const out=[];
  for(let i=0;i<ways.length;i++){limShow=0;limV=null;limDefAt=0;updLimit({lat:cLat+0.005,lon:cLon+i*0.02,speed:(kmh||10)/3.6});const e=$('lim');
    out.push([e.style.display==='none'?null:+$('limv').textContent,e.classList.contains('imp'),e.classList.contains('trl'),limAt(cLat+0.005,cLon+i*0.02,0)])}
  return out}"""
NAG="""(a)=>{const [cLat,cLon,w,kmh]=a;const o=Date.now,t0=o();try{
  vecData=Object.assign(vecData,{lat:cLat,lon:cLon,P:{},B:[],SP:buildSP({elements:[{type:'way',id:1,tags:w,geometry:[{lat:cLat,lon:cLon},{lat:cLat+0.01,lon:cLon}]}]},cLat,cLon)});
  lastH=0;overSince=0;lastOverSay=0;limShow=0;limV=null;window.__say=[];const os=say;say=function(){window.__say.push([arguments[0],arguments[1]]);return os.apply(this,arguments)};
  const P={lat:cLat+0.005,lon:cLon,speed:kmh/3.6};
  try{Date.now=()=>t0;updLimit(P);Date.now=()=>t0+8000;updLimit(P);Date.now=()=>t0+16000;updLimit(P)}finally{say=os}
  return {v:+$('limv').textContent,over:$('speed').classList.contains('over'),say:window.__say.filter(x=>x[0]==='over').map(x=>x[1])}}finally{Date.now=o}}"""
TOW="(a)=>{const [on,hv]=a;const e=$('trlOn'),h=$('trlHv');if(e.checked!==on)e.click();if(h.checked!==hv)h.click();return [e.checked,h.checked,localStorage.getItem('trlOn'),localStorage.getItem('trlHv')]}"
PLW=[{'highway':'motorway','ref':'A4','maxspeed':'140'},{'highway':'trunk','motorroad':'yes','ref':'S8','maxspeed':'120'},{'highway':'primary','oneway':'yes','lanes':'2','maxspeed':'100'},
     {'highway':'primary','maxspeed':'90'},{'highway':'residential','maxspeed':'50'},{'highway':'primary','maxspeed':'60'},{'highway':'motorway','ref':'A1'},
     {'highway':'primary','oneway':'yes','maxspeed':'100'},{'highway':'trunk','motorroad':'yes','ref':'S5'}]
DEW=[{'highway':'motorway','ref':'A4','maxspeed':'none'},{'highway':'motorway','ref':'A13'},{'highway':'primary','maxspeed':'100'},{'highway':'residential','maxspeed':'30'}]
ATW=[{'highway':'motorway','ref':'A1','maxspeed':'130'},{'highway':'trunk','motorroad':'yes','ref':'S1','maxspeed':'100'},{'highway':'primary','maxspeed':'100'},{'highway':'primary','maxspeed':'70'}]
ITW=[{'highway':'motorway','ref':'A4','maxspeed':'130'},{'highway':'trunk','motorroad':'yes','ref':'SS36','maxspeed':'110'},{'highway':'primary','maxspeed':'90'}]
HRW=[{'highway':'motorway','ref':'A1','maxspeed':'130'},{'highway':'trunk','motorroad':'yes','ref':'D1','maxspeed':'110'},{'highway':'primary','maxspeed':'90'}]
XKW=[{'highway':'motorway','ref':'R7','maxspeed':'130'}];UKW=[{'highway':'motorway','ref':'M25','maxspeed':'50 mph'}]   # kraje bez danych o przyczepie (Kosowo, Wielka Brytania)
N730=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=730   # od 730 – Holandia z danymi
def vals(r):return [x[:3] for x in r]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof trlCap==='function'&&!!$('trlOn')"):
            t('jazda z przyczepą (trlCap, przełącznik)',False);await b.close();t.end();return
        await pg.evaluate("()=>{openSettings();setCat('car')}");await pg.wait_for_timeout(400)
        s=await pg.evaluate("""()=>{const a=$('trlOn'),hl=$('trlHvL'),l=a.closest('label'),r=l.getBoundingClientRect();
          return {lab:l.textContent.trim(),vis:r.width>150&&r.height>=20,ch:a.checked,hv:getComputedStyle(hl).display,info:($('trlInfo')||{}).textContent||'',sec:!!a.closest('[data-g="car"]'),ls:localStorage.getItem('trlOn')}}""")
        t('ustawienia → Samochód: „Jazda z przyczepą – limity prędkości dla zestawu” (wyłączona), „Zestaw cięższy niż 3,5 t” ukryty, opis o limitach w Polsce',
          s['lab']=='Jazda z przyczepą – limity prędkości dla zestawu' and s['vis'] and not s['ch'] and s['hv']=='none' and s['sec'] and s['info'].startswith('W Polsce auto z przyczepą może jechać najwyżej 80 km/h') and s['ls'] is None,s)
        q=await pg.evaluate(TOW,[True,False]);hv=await pg.evaluate("()=>[getComputedStyle($('trlHvL')).display,$('trlHvL').textContent.trim()]")
        t('po włączeniu: zapis w pamięci, widać „Zestaw cięższy niż 3,5 t (suma dopuszczalnych mas auta i przyczepy)”',q==[True,False,'true','false'] and hv[0]!='none' and hv[1]=='Zestaw cięższy niż 3,5 t (suma dopuszczalnych mas auta i przyczepy)',(q,hv))
        await pg.evaluate("()=>{const e=$('trlOn').closest('label');e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/ustawienia_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{try{closeSettings()}catch(e){$('settings').classList.remove('open')}}");await pg.wait_for_timeout(300)
        ok=False
        for _ in range(40):
            if await pg.evaluate("()=>!!(vec&&vecData)"):ok=True;break
            await pg.wait_for_timeout(250)
        t('mapa wektorowa gotowa',ok)
        on=await pg.evaluate(SIGN,[51.10,17.00,PLW,10]);await pg.evaluate(TOW,[False,False]);off=await pg.evaluate(SIGN,[51.10,17.00,PLW,10]);await pg.evaluate(TOW,[True,False])
        t('Polska z przyczepą: 140/120/100 (dwujezdniowa, 2 pasy) → 80, 90 → 70, 50 i 60 bez zmian, autostrada bez tagu → 80, jednokierunkowa bez liczby pasów → 70, ekspresowa bez limitu → 80 na szaro; znaczek przyczepy',
          vals(on)==[[80,False,True],[80,False,True],[80,False,True],[70,False,True],[50,False,True],[60,False,True],[80,False,True],[70,False,True],[80,True,True]],on)
        t('Polska bez przyczepy – jak dotąd (140, 120, 100, 90, 50, 60, 140, 100), bez znaczka',vals(off)[:8]==[[140,False,False],[120,False,False],[100,False,False],[90,False,False],[50,False,False],[60,False,False],[140,False,False],[100,False,False]] and not off[8][2],off)
        t('zapowiedź zmiany limitu (limAt) z przyczepą – limit zestawu (80, 80, 80, 70, 50, 60, 80, 70); bez przyczepy – jak dotąd',[x[3] for x in on][:8]==[80,80,80,70,50,60,80,70] and [x[3] for x in off][:8]==[140,120,100,90,50,60,140,100],([x[3] for x in on],[x[3] for x in off]))
        await pg.evaluate("()=>{const l=$('lim');l.scrollIntoView&&0}")
        on=await pg.evaluate(SIGN,[51.05,13.60,DEW,10]);await pg.evaluate(TOW,[False,False]);off=await pg.evaluate(SIGN,[51.05,13.60,DEW,10]);await pg.evaluate(TOW,[True,False])
        t('Niemcy z przyczepą: autostrada bez limitu (i bez tagu) → 80 (znak pewny), krajowa 100 → 80, 30 bez zmian; bez przyczepy – autostrady bez znaku, 100, 30',
          vals(on)==[[80,False,True],[80,False,True],[80,False,True],[30,False,True]] and [x[0] for x in off]==[None,None,100,30] and [x[3] for x in on]==[80,80,80,30],(on,off))
        on=await pg.evaluate(SIGN,[48.20,16.00,ATW,10]);await pg.evaluate(TOW,[True,True]);hvy=await pg.evaluate(SIGN,[48.20,16.00,ATW,10]);await pg.evaluate(TOW,[True,False])
        t('Austria: zestaw do 3,5 t – autostrada 130 → 100, ekspresowa 100, krajowa 100 → 80, 70 bez zmian; cięższy – 80, 80, 70, 70',
          [x[0] for x in on]==[100,100,80,70] and [x[0] for x in hvy]==[80,80,70,70] and all(x[2] and not x[1] for x in on+hvy),(on,hvy))
        it=await pg.evaluate(SIGN,[45.50,9.00,ITW,10]);hr=await pg.evaluate(SIGN,[45.50,15.90,HRW,10])
        t('Włochy: autostrada 130 → 80, ekspresowa 110 → 70, krajowa 90 → 70; Chorwacja: 130 → 90, 110 → 80, 90 → 80',[x[0] for x in it]==[80,70,70] and [x[0] for x in hr]==[90,80,80],(it,hr))
        fr=await pg.evaluate(SIGN,[42.55,21.05,XKW,10]);uk=await pg.evaluate(SIGN,[51.50,-0.10,UKW,10])
        await pg.evaluate(TOW,[False,False]);fr0=await pg.evaluate(SIGN,[42.55,21.05,XKW,10]);await pg.evaluate(TOW,[True,False])
        t('Kosowo i Wielka Brytania (bez danych o przyczepie): limit dla samochodu na szaro (130, 80), ze znaczkiem, bez zapowiedzi; bez przyczepy – 130 pewny',
          vals(fr)==[[130,True,True]] and vals(uk)==[[80,True,True]] and fr[0][3] is None and vals(fr0)==[[130,False,False]],(fr,uk,fr0))
        await pg.evaluate(SIGN,[51.10,17.00,PLW[3:4],10]);await pg.wait_for_timeout(100)
        await pg.evaluate("()=>{limShow=Date.now()}");await pg.screenshot(path=f'{OUT}/znak_przyczepa_{VER.split()[-1]}.png')
        n=await pg.evaluate(NAG,[51.10,17.00,{'highway':'primary','maxspeed':'90'},85])
        t('z przyczepą na drodze 90 przy 85 km/h: znak 70, prędkość na czerwono, upomnienie „Proszę zwolnić. Obowiązuje ograniczenie do 70 kilometrów na godzinę.”',
          n['v']==70 and n['over'] and n['say']==['Proszę zwolnić. Obowiązuje ograniczenie do 70 kilometrów na godzinę.'],n)
        n=await pg.evaluate(NAG,[42.55,21.05,{'highway':'motorway','maxspeed':'130'},145])
        t('Kosowo z przyczepą (szary znak) przy 145 km/h – bez upomnienia',n['v']==130 and n['say']==[],n)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,[(50.09,18.22),(48.21,16.37)],f'{nx}-07-15T10:00');z=await pg.evaluate(Q['ZC'])
        cz=[c for c in z['C'] if c and c[0]=='Czechy'];at=[c for c in z['C'] if c and c[0]=='Austria']
        t('planer Racibórz → Wiedeń z przyczepą: „Z przyczepą:” zaraz po limitach – Czechy 80 (także autostrady), Austria – zestaw do 3,5 t i cięższy',
          ok and bool(cz) and bool(at) and cz[0][2]=='Z przyczepą: 80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach.'
          and at[0][2]=='Z przyczepą: zestaw do 3,5 t – 80 poza obszarem zabudowanym, 100 na drogach ekspresowych i autostradach (przyczepa do 750 kg – 100 także poza obszarem zabudowanym); cięższy – 70 poza obszarem zabudowanym, 80 na drogach ekspresowych i autostradach.',(ok,z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/planer_przyczepa_{VER.split()[-1]}.png')
        await pg.evaluate(TOW,[False,False]);await pg.wait_for_timeout(300);z=await pg.evaluate(Q['ZC'])
        t('wyłączenie przy otwartym planerze – ramka bez „Z przyczepą:”',bool(z['C']) and not any(x.startswith('Z przyczepą:') for c in z['C'] for x in c),z)
        await pg.evaluate(TOW,[True,False]);await pg.wait_for_timeout(300);z=await pg.evaluate(Q['ZC'])
        t('ponowne włączenie – wiersz wraca',sum(1 for c in z['C'] for x in c if x.startswith('Z przyczepą:'))==2,z)
        ok=await Q['plan'](pg,[(51.36,6.42),(51.37,6.05)],f'{nx}-07-15T10:00');z=await pg.evaluate(Q['ZC'])
        nl=[c for c in z['C'] if c and c[0]=='Holandia'];de=[c for c in z['C'] if c and c[0]=='Niemcy']
        t('Niemcy → Holandia: Niemcy – „80 poza obszarem zabudowanym, także na autostradach”, Holandia – '+('80 / 90 (od 730)' if N730 else 'bez danych (znak na szaro)'),
          ok and bool(nl) and bool(de) and de[0][2]=='Z przyczepą: 80 poza obszarem zabudowanym, także na autostradach.'
          and nl[0][2]==('Z przyczepą: 80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach.' if N730 else 'Z przyczepą: limitów dla auta z przyczepą aplikacja tu nie zna – mogą być niższe niż dla samochodu (znak na szaro).'),(ok,z))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (planer)',not err,err[:3])
        await b.close()
        b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        st=await pg.evaluate("()=>[$('trlOn').checked,getComputedStyle($('trlHvL')).display!=='none']")
        bad=[];tx={}
        for hv in (False,True):
            await pg.evaluate(TOW,[True,hv])
            for k in ('PL','DE','CZ','SK','AT','HU','SI','HR','IT'):
                o=await pg.evaluate("(k)=>{const t=bdTx(k);evToast('🏁 Za 2,9 km: '+CTRY_NM[k],t,null,20000);const e=$('evT2');return {k,t,clip:e.scrollHeight>e.clientHeight+1}}",k)
                tx[k+('+' if hv else '')]=o['t']
                if o['clip']:bad.append(o)
                if k=='AT' and not hv:await pg.screenshot(path=f'{OUT}/okienko_AT_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(40)
        t('po uruchomieniu z zapisaną przyczepą – przełącznik włączony, „cięższy” widoczny',st==[True,True],st)
        t('przypomnienie przed granicą z przyczepą: „Limity z przyczepą: 80 poza zabudową, 100 na autostradach.” (Austria), cięższy – „70 poza zabudową, 80 na autostradach”; Niemcy z fotoradarami',
          tx.get('AT')=='Limity z przyczepą: 80 poza zabudową, 100 na autostradach.' and tx.get('AT+')=='Limity z przyczepą: 70 poza zabudową, 80 na autostradach.'
          and tx.get('DE')=='Limity z przyczepą: 80 poza zabudową i na autostradach. Fotoradary: bez ostrzeżeń (zakaz).' and tx.get('PL')=='Limity z przyczepą: 70 poza zabudową, 80 na autostradach.',tx)
        t('320×568: okienko przypomnienia z przyczepą nie jest ucięte (9 krajów, oba zestawy)',not bad,bad)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (320×568)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
