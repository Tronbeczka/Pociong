# Wersja 715: Łotwa, Estonia, Finlandia, Szwecja, Norwegia – ctryAt (miasta, wybrzeża, wyspy: Sarema, Gotlandia, Tromsø) i poza obsługiwanymi (Wyspy
# Alandzkie, Petersburg, Murmańsk, Svalbard, Szetlandy); limity (limMw: SE 110, NO/FI/LV/EE bez zgadywania; limDefCtry: SE 70, NO/FI 80, LV/EE 90; wyraźnie poza
# obsługiwanymi krajami – bez szarego znaku: Londyn, Wyspy Alandzkie, Kijów – także w limDefault na mapie; bez miejsca – jak dotąd); buildSP – „SE:rural” 70,
# „NO:rural” 80, „FI:urban” 50, autostrada bez tagu w Szwecji 110, w Norwegii – bez limitu; planer Malmö → Oslo (E6, styczeń) – „kraje: Szwecja → Norwegia”,
# ramka rozwinięta z oponami; Suwałki → Tallin (Via Baltica, styczeń) – „kraje: Polska → Litwa → Łotwa → Estonia”, Łotwa i Estonia z czasem; Helsinki → Tampere
# (lipiec) – ramka zwinięta, Finlandia z czasem; Hamburg → Kopenhaga → Malmö przez mosty (Wielki Bełt, Sund) – „kraje: Niemcy → Dania → Szwecja”; okienko
# przypomnienia nie jest ucięte (320×568, 390×844); przed granicą Łotwa → Estonia (Ainaži → Ikla) i na moście przez Sund (Dania → Szwecja)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v715.html');VER=os.environ.get('VER','wersja 715')
OUT='/tmp/shots/v715';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('\nasync def main(');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
PTS=[['Ryga',56.949,24.105,'LV'],['Dyneburg',55.875,26.536,'LV'],['Lipawa (nad morzem)',56.505,21.011,'LV'],['Tallin (nad morzem)',59.437,24.754,'EE'],['Tartu',58.378,26.729,'EE'],
     ['Kuressaare (Sarema)',58.253,22.485,'EE'],['Helsinki (nad morzem)',60.170,24.938,'FI'],['Tampere',61.498,23.761,'FI'],['Oulu',65.012,25.465,'FI'],['Rovaniemi',66.503,25.729,'FI'],
     ['Sztokholm',59.329,18.069,'SE'],['Göteborg',57.709,11.975,'SE'],['Malmö (nad morzem)',55.605,13.004,'SE'],['Kiruna',67.856,20.225,'SE'],['Visby (Gotlandia)',57.634,18.294,'SE'],
     ['Oslo',59.914,10.752,'NO'],['Bergen (nad morzem)',60.391,5.322,'NO'],['Trondheim',63.431,10.395,'NO'],['Tromsø (wyspa)',69.649,18.956,'NO'],['Wilno (LT)',54.687,25.280,'LT'],
     ['Kopenhaga (DK)',55.676,12.568,'DK'],['Mariehamn (Wyspy Alandzkie – poza)',60.097,19.935,None],['Petersburg (poza)',59.939,30.316,None],['Murmańsk (poza)',68.970,33.075,None],
     ['Svalbard (poza)',78.22,15.65,None],['Szetlandy (poza)',60.39,-1.2,None],['Zatoka Botnicka',63.0,20.5,None]]
MO=[(55.60,13.00),(55.70,13.19),(56.05,12.69),(56.24,12.86),(56.40,12.98),(56.51,13.04),(56.67,12.86),(56.90,12.50),(57.11,12.25),(57.49,12.08),(57.71,11.97),(58.35,11.94),(58.94,11.20),(59.096,11.27),(59.28,11.11),(59.38,10.75),(59.60,10.75),(59.91,10.75)]
VB=[(54.10,22.93),(54.38,23.35),(54.56,23.35),(54.90,23.90),(55.73,24.36),(56.41,24.19),(56.95,24.11),(57.26,24.41),(57.75,24.36),(57.86,24.36),(58.07,24.49),(58.39,24.50),(58.90,24.43),(59.44,24.75)]
HT=[(60.17,24.94),(61.00,24.45),(61.50,23.76)]
HKM=[(53.55,9.99),(54.32,9.75),(54.80,9.43),(55.49,9.47),(55.40,10.38),(55.31,10.79),(55.290,10.860),(55.3117,10.9064),(55.330,10.950),(55.337,10.985),(55.3419,11.0361),(55.347,11.100),(55.45,11.80),(55.62,12.45),(55.618,12.645),(55.600,12.715),(55.5845,12.7729),(55.5753,12.8269),(55.5640,12.8930),(55.5625,12.915),(55.60,13.00)]
NEW=['LV','EE','FI','SE','NO']
VN=int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0
TL={'SE':['Opłaty drogowe: w Sztokholmie i Göteborgu opłata kongestyjna, a w Motali, Sundsvall i na moście Skurubron – za przejazd mostem; naliczane automatycznie z kamer – rachunek dla auta z zagraniczną rejestracją przysyła EPASS24 (epass24.com).'],
    'NO':['Opłaty drogowe: na drogach płatnych i części promów opłata naliczana automatycznie z kamer (AutoPASS); auto z zagraniczną rejestracją warto przed wyjazdem zarejestrować na epass24.com – bez dodatkowej opłaty za ustalenie właściciela.']} if VN>=716 else {'SE':[],'NO':[]}   # od 716 – opłaty drogowe
CZ='Czas: o godzinę później niż w Polsce.'
LIMDEF="""(a)=>{const [la,lo]=a;if(!vec||!vecData||!vctx)return 'brak mapy wektorowej';const o={lat:vecData.lat,lon:vecData.lon,P:vecData.P,B:vecData.B};
  try{vecData.lat=la;vecData.lon=lo;vecData.P={pr:new Path2D('M -200 0 L 200 0')};vecData.B=[];limDefAt=0;return limDefault({lat:la,lon:lo})}finally{Object.assign(vecData,o);limDefAt=0}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w nowych krajach, nad morzem i poza obsługiwanymi',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc – Łotwa, Estonia, Finlandia, Szwecja, Norwegia (z wybrzeżem, Saremą, Gotlandią, Tromsø), poza obsługiwanymi (Wyspy Alandzkie, Petersburg, Svalbard)',r==[],r)
        q=await pg.evaluate("""()=>[limMw('SE','E4'),limMw('NO','E6'),limMw('FI','VT1'),limMw('LV','A1'),limMw('EE','E20'),limDefCtry('SE','pr',false,59,15),limDefCtry('NO','pr',false,60,10),
          limDefCtry('FI','pr',false,62,25),limDefCtry('LV','pr',false,57,25),limDefCtry('EE','pr',false,58.5,25),limDefCtry('SE','pr',true,59,15),CTRY_NM.NO,CTRY_GEN.SE,CTRY_GEN.FI,CTRY_GEN.LV,CTRY_GEN.EE]""")
        t('limity: autostrada bez tagu SE 110, NO/FI/LV/EE – bez znaku; poza zabudową SE 70, NO i FI 80, LV i EE 90, w zabudowie 50; „Norwegia”, „Szwecji”, „Finlandii”, „Łotwy”, „Estonii”',
          q==[110,None,None,None,None,70,80,80,90,90,50,'Norwegia','Szwecji','Finlandii','Łotwy','Estonii'],q)
        q=await pg.evaluate("()=>[limDefCtry(null,'pr',false,51.507,-0.128),limDefCtry(null,'mw',false,51.55,-0.30),limDefCtry(null,'pr',false,60.097,19.935),limDefCtry(null,'pr',false,50.45,30.52),limDefCtry(null,'pr',false),limDefCtry(null,'mw',false)]")
        t('poza obsługiwanymi krajami (Londyn – droga i autostrada, Wyspy Alandzkie, Kijów) – bez szarego znaku; bez miejsca – jak dotąd (90, 120)',q==[None,None,None,None,90,120],q)
        a=await pg.evaluate(LIMDEF,[51.507,-0.128]);c=await pg.evaluate(LIMDEF,[51.10,17.03])
        t('szary znak na mapie (droga poza zabudową): w Londynie – bez znaku, we Wrocławiu – 90',a is None and c==90,(a,c))
        q=await pg.evaluate("""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
          return buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'E4'},geometry:g(59.40,17.90)},{type:'way',id:2,tags:{highway:'motorway',ref:'E6'},geometry:g(59.80,10.80)},
            {type:'way',id:3,tags:{highway:'secondary',maxspeed:'SE:rural'},geometry:g(59.50,16.00)},{type:'way',id:4,tags:{highway:'secondary',maxspeed:'NO:rural'},geometry:g(60.50,10.50)},
            {type:'way',id:5,tags:{highway:'residential',maxspeed:'FI:urban'},geometry:g(60.20,24.90)},{type:'way',id:6,tags:{highway:'primary',maxspeed:'LV:rural'},geometry:g(56.80,25.00)},
            {type:'way',id:7,tags:{highway:'primary',maxspeed:'EE:rural'},geometry:g(58.80,25.50)},{type:'way',id:8,tags:{highway:'motorway',ref:'VT1'},geometry:g(60.30,24.00)}]},60,18).map(e=>e.v)}""")
        t('buildSP: autostrada bez tagu w Szwecji 110, w Norwegii i Finlandii – bez limitu; „SE:rural” 70, „NO:rural” 80, „FI:urban” 50, „LV:rural” 90, „EE:rural” 90',q==[110,None,70,80,50,90,90,None],q)
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,MO,f'{nx}-01-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        op=await pg.evaluate("()=>{const d=$('zginfo').querySelector('details');return !!(d&&d.open)}")
        se=[c for c in z['C'] if c and c[0]=='Szwecja'];no=[c for c in z['C'] if c and c[0]=='Norwegia']
        t('Malmö → Oslo (E6, styczeń): „kraje: Szwecja → Norwegia”, ramka rozwinięta; Szwecja – limity, alkohol 0,2 ‰, opony przy warunkach zimowych; Norwegia – opony z kolcami od 1 listopada',
          ok and op and ' · kraje: Szwecja → Norwegia' in ri and z['sum']=='Przepisy za granicą: Szwecja, Norwegia' and bool(se) and bool(no)
          and se[0]==['Szwecja','Limity prędkości: 50 w zabudowie, 70 poza (często według znaków 80–100), 110 na autostradach (miejscami 120).','Alkohol: limit 0,2 ‰.',
                      'Opony zimowe: od 1 grudnia do 31 marca obowiązkowe, gdy na drogach panują warunki zimowe; opony bez kolców muszą mieć symbol góry z płatkiem śniegu (3PMSF).']+TL['SE']
          and no[0]==['Norwegia','Limity prędkości: 50 w zabudowie, 80 poza, na autostradach według znaków 90–110.','Alkohol: limit 0,2 ‰.',
                      'Opony zimowe: przy śniegu i lodzie opony muszą zapewniać przyczepność, a gdy trzeba – łańcuchy; opony z kolcami tylko od 1 listopada do pierwszego poniedziałku po Poniedziałku Wielkanocnym (na północy od 16 października do 30 kwietnia).']+TL['NO'],(ok,op,ri[:220],z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/ramka_se_no_{VER.split()[-1]}.png')
        ok=await Q['plan'](pg,VB,f'{nx}-01-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        lv=[c for c in z['C'] if c and c[0]=='Łotwa'];ee=[c for c in z['C'] if c and c[0]=='Estonia']
        t('Suwałki → Tallin (Via Baltica, styczeń): „kraje: Polska → Litwa → Łotwa → Estonia”; Łotwa i Estonia – limity, alkohol, opony od 1 grudnia do 1 marca, „Czas: o godzinę później”',
          ok and ' · kraje: Polska → Litwa → Łotwa → Estonia' in ri and z['sum']=='Przepisy za granicą: Litwa, Łotwa, Estonia' and bool(lv) and bool(ee)
          and lv[0]==['Łotwa','Limity prędkości: 50 w zabudowie, 90 poza (na drogach szutrowych 80), latem na części dróg według znaków 100–110, na drodze szybkiego ruchu 120 (zimą 110).',
                      'Alkohol: limit 0,5 ‰ (początkujący – 0,2 ‰).','Opony zimowe: od 1 grudnia do 1 marca obowiązkowe, niezależnie od pogody.',CZ]
          and ee[0]==['Estonia','Limity prędkości: 50 w zabudowie, 90 poza, na drogach z rozdzielonymi jezdniami według znaków – latem 100–120, zimą do 100.','Alkohol: limit 0,2 ‰.',
                      'Opony zimowe: od 1 grudnia do 1 marca obowiązkowe, niezależnie od pogody; opony bez kolców muszą mieć symbol góry z płatkiem śniegu (3PMSF).',CZ],(ok,ri[:220],z))
        ok=await Q['plan'](pg,HKM,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        t('Hamburg → Kopenhaga → Malmö (mosty przez Wielki Bełt i Sund): „kraje: Niemcy → Dania → Szwecja”, w ramce Niemcy, Dania, Szwecja',
          ok and ' · kraje: Niemcy → Dania → Szwecja' in ri and z['sum']=='Przepisy za granicą: Niemcy, Dania, Szwecja',(ok,ri[:220],z['sum']))
        ok=await Q['plan'](pg,HT,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        op=await pg.evaluate("()=>{const d=$('zginfo').querySelector('details');return !!(d&&d.open)}")
        fi=[c for c in z['C'] if c and c[0]=='Finlandia']
        t('Helsinki → Tampere (lipiec): ramka zwinięta, Finlandia – limity, alkohol 0,5 ‰, „Czas: o godzinę później”, bez opon zimowych; bez listy krajów (jeden kraj)',
          ok and not op and ' · kraje:' not in ri and z['sum']=='Przepisy za granicą: Finlandia' and bool(fi)
          and fi[0]==['Finlandia','Limity prędkości: 50 w zabudowie, 80 poza, na autostradach według znaków – latem zwykle 120, zimą 100.','Alkohol: limit 0,5 ‰.',CZ],(ok,op,ri[:220],z))
        q=await pg.evaluate("(d)=>{const x=new Date(d);return [WT_C.FI&&wtIn('FI',x),WT_C.FI[2]]}",f'{nx}-01-15T10:00')
        t('Finlandia zimą – opony: „od 1 listopada do 31 marca obowiązkowe, gdy wymaga tego pogoda lub stan drogi – także dla aut z zagraniczną rejestracją; … (3PMSF)”',
          q==[True,'od 1 listopada do 31 marca obowiązkowe, gdy wymaga tego pogoda lub stan drogi – także dla aut z zagraniczną rejestracją; opony bez kolców muszą mieć symbol góry z płatkiem śniegu (3PMSF).'],q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k in NEW:
                o=await pg.evaluate("(k)=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight}}",k)
                if o['clip']:bad.append(o)
                if k=='EE':await pg.screenshot(path=f'{OUT}/okienko_EE_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte dla Łotwy, Estonii, Finlandii, Szwecji i Norwegii',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
        A=(57.76,24.36);B=(58.00,24.45)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],10,30);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Estonia'))")
        t('przed granicą Łotwa → Estonia (Ainaži → Ikla): „Za … : Estonia” · „Limity: 50 w zabudowie, 90 poza (latem na części dróg 110–120).”',
          ok and bd is not None and bd[1:]==['LV','EE'] and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 90 poza (latem na części dróg 110–120).',(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
        A=(55.618,12.645);B=(55.5625,12.915)   # Sund: Kastrup → tunel → Peberholm → most → Lernacken
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],107,25);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Szwecja'))")
        t('Sund: Kastrup → tunel → Peberholm → most (granica na moście, ok. 11 km od startu): „Za … : Szwecja” · „Limity: 50 w zabudowie, 70 poza, 110 na autostradach.”',
          ok and bd is not None and bd[1:]==['DK','SE'] and 9800<=bd[0]<=11800 and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 70 poza, 110 na autostradach.',(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Sund)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
