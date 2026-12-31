# Wersja 708: Holandia, Belgia, Luksemburg, Dania, Francja – ctryAt dla miast i nadmorskich miejsc (Ostenda, Calais, Brest, Ajaccio, Kopenhaga, Esbjerg,
# Bornholm), poza obsługiwanymi (Londyn, Malmö, Barcelona, kanał La Manche); limity (limMw: NL bez zgadywania, BE 120, LU/DK/FR 130; limDefCtry: Belgia poza
# zabudową i Bruksela – bez znaku; buildSP – „BE-VLG:rural” 70); planer Wrocław → Amsterdam (lipiec) – „kraje: Polska → Niemcy → Holandia”, ramka z Holandią;
# Frankfurt → Luksemburg → Paryż (styczeń) – ramka rozwinięta: Luksemburg i Francja z oponami zimowymi, Francja ze zdaniem o fotoradarach; warstwa
# fotoradarów bez Paryża; okienko znaku w Paryżu – bez fotoradaru, w Amsterdamie – jest; „czy są fotoradary?” w Paryżu; okienko przypomnienia nie jest
# ucięte dla 5 nowych krajów (320×568, 390×844); przed granicą Niemcy → Francja (Kehl → Strasburg) – przypomnienie z limitami i fotoradarami
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v708.html');VER=os.environ.get('VER','wersja 708')
OUT='/tmp/shots/v708';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('\nasync def main(');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
PTS=[['Amsterdam',52.368,4.904,'NL'],['Rotterdam',51.924,4.478,'NL'],['Groningen',53.219,6.567,'NL'],['Bruksela',50.850,4.352,'BE'],['Antwerpia',51.219,4.403,'BE'],['Ostenda (nad morzem)',51.215,2.929,'BE'],
     ['Liège',50.633,5.580,'BE'],['Luksemburg',49.612,6.132,'LU'],['Kopenhaga (nad morzem)',55.676,12.568,'DK'],['Esbjerg (nad morzem)',55.477,8.459,'DK'],['Rønne (Bornholm)',55.101,14.706,'DK'],
     ['Paryż',48.857,2.352,'FR'],['Lyon',45.764,4.836,'FR'],['Calais (nad morzem)',50.951,1.859,'FR'],['Brest (nad morzem)',48.390,-4.486,'FR'],['Ajaccio (Korsyka)',41.919,8.739,'FR'],
     ['Strasburg',48.573,7.752,'FR'],['Akwizgran (DE)',50.775,6.084,'DE'],['Flensburg (DE)',54.794,9.447,'DE'],['Genewa (CH)',46.204,6.143,'CH'],
     ['Londyn (poza obsługiwanymi)',51.507,-0.128,None],['Malmö (poza; od 715 – Szwecja)',55.605,13.004,'SE' if VER.split()[-1].isdigit() and int(VER.split()[-1])>=715 else None],['Barcelona (poza)',41.385,2.173,None],['kanał La Manche',50.5,0.5,None],['Morze Północne',54.5,5.5,None]]
AMS=[(51.10,17.03),(52.52,13.40),(52.37,4.90)]
PAR=[(50.11,8.68),(49.75,6.64),(49.61,6.13),(49.12,6.18),(48.86,2.35)]
CB='Fotoradary: korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.'
SIG="""(x)=>{signsNext=Date.now()+1e9;signs={list:[],haz:[{id:'h'+x[2],lat:x[0]+250/111195,lon:x[1],kind:'camera',avg:false,ms:null}]};lastH=0;
  $('sig').classList.remove('on');signCheck({lat:x[0],lon:x[1],speed:20,heading:0});return {on:$('sig').classList.contains('on'),t:$('sigt').textContent}}"""
NEW=['NL','BE','LU','DK','FR']
VN=int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0
LZ={'NL':['Strefy w miastach: w Amsterdamie, Arnhem, Hadze i Utrechcie strefy ekologiczne dla aut z silnikiem Diesla – wjazd tylko od normy Euro 4 albo Euro 5 (zależnie od miasta).'],
    'FR':['Strefy w miastach: w strefach ZFE (m.in. Paryż, Lyon, Grenoble, Strasburg) potrzebna naklejka Crit’Air, zamawiana wcześniej tylko na certificat-air.gouv.fr; starsze auta mogą mieć zakaz wjazdu.']} if VN>=709 else {'NL':[],'FR':[]}   # od 709 – wiersz o strefach w miastach
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w nowych krajach, nad morzem i poza obsługiwanymi',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc w nowych krajach, nad morzem (Ostenda, Calais, Brest, Ajaccio, Kopenhaga, Bornholm) i poza obsługiwanymi (Londyn, Malmö, Barcelona)',r==[],r)
        q=await pg.evaluate("""()=>[limMw('NL','A2'),limMw('BE','E40'),limMw('LU','A1'),limMw('DK','E45'),limMw('FR','A6'),limDefCtry('BE','pr',false,51.1,4.0),limDefCtry('BE','pr',true,50.85,4.352),
          limDefCtry('BE','pr',true,51.219,4.403),limDefCtry('NL','pr',false,52,5),limDefCtry('LU','pr',false,49.8,6.1),limDefCtry('FR','pr',false,47,2),CTRY_NM.NL,CTRY_GEN.LU,CTRY_GEN.DK]""")
        t('limity: autostrada bez tagu NL – bez znaku, BE 120, LU/DK/FR 130; poza zabudową BE i Bruksela – bez znaku, Antwerpia 50, NL 80, LU 90, FR 80; „Holandia”, „Luksemburga”, „Danii”',
          q==[None,120,130,130,130,None,None,50,80,90,80,'Holandia','Luksemburga','Danii'],q)
        q=await pg.evaluate("""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
          return buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'A2'},geometry:g(52.20,5.00)},{type:'way',id:2,tags:{highway:'motorway',ref:'A6'},geometry:g(47.00,3.00)},
            {type:'way',id:3,tags:{highway:'motorway',ref:'E40'},geometry:g(50.90,4.60)},{type:'way',id:4,tags:{highway:'secondary',maxspeed:'BE-VLG:rural'},geometry:g(51.00,3.80)},
            {type:'way',id:5,tags:{highway:'residential',maxspeed:'FR:zone30'},geometry:g(48.85,2.35)},{type:'way',id:6,tags:{highway:'motorway',maxspeed:'100','maxspeed:conditional':'130 @ (19:00-06:00)'},geometry:g(52.30,4.95)}]},50,4).map(e=>e.v)}""")
        t('buildSP: autostrada bez tagu w Holandii – bez limitu (null), we Francji 130, w Belgii 120; „BE-VLG:rural” 70, „FR:zone30” 30, tag 100 – 100',q==[None,130,120,70,30,100],q)
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,AMS,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        nl=[c for c in z['C'] if c and c[0]=='Holandia']
        t('Wrocław → Amsterdam (lipiec): „kraje: Polska → Niemcy → Holandia”, w ramce Holandia – limity (w godz. 6–19 zwykle 100) i alkohol (krócej niż 5 lat – 0,2 ‰), bez opon zimowych',
          ok and ' · kraje: Polska → Niemcy → Holandia' in ri and z['sum']=='Przepisy za granicą: Niemcy, Holandia' and bool(nl)
          and nl[0]==['Holandia','Limity prędkości: 50 w zabudowie, 80 poza, 100 na drogach ekspresowych, 130 na autostradach (w godz. 6–19 zwykle 100).','Alkohol: limit 0,5 ‰ (prawo jazdy krócej niż 5 lat – 0,2 ‰).']+LZ['NL'],(ok,ri[:220],z))
        ok=await Q['plan'](pg,PAR,f'{nx}-01-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        op=await pg.evaluate("()=>{const d=$('zginfo').querySelector('details');return !!(d&&d.open)}")
        lu=[c for c in z['C'] if c and c[0]=='Luksemburg'];fr=[c for c in z['C'] if c and c[0]=='Francja']
        t('Frankfurt → Luksemburg → Paryż (styczeń): „kraje: Niemcy → Luksemburg → Francja”, ramka rozwinięta; Luksemburg – opony przy warunkach zimowych; Francja – fotoradary, alkohol, opony w górach',
          ok and op and ' · kraje: Niemcy → Luksemburg → Francja' in ri and z['sum']=='Przepisy za granicą: Niemcy, Luksemburg, Francja' and bool(lu) and bool(fr)
          and lu[0]==['Luksemburg','Limity prędkości: 50 w zabudowie, 90 poza, 130 na autostradach (w deszczu 110).','Alkohol: limit 0,5 ‰ (początkujący i kierowcy zawodowi – 0,2 ‰).',
                      'Opony zimowe: obowiązkowe przy gołoledzi, śniegu, błocie pośniegowym, lodzie lub szronie na drodze – na wszystkich kołach, z oznaczeniem M+S albo symbolem góry z płatkiem śniegu.']
          and fr[0][:4]==['Francja','Limity prędkości: 50 w zabudowie, 80 poza (na części dróg 90), 110 na drogach ekspresowych (w deszczu 100), 130 na autostradach (w deszczu 110).',CB,'Alkohol: limit 0,5 ‰ (prawo jazdy krócej niż 3 lata – 0,2 ‰).']
          and len(fr[0])==5+len(LZ['FR']) and fr[0][4].startswith('Opony zimowe: od 1 listopada do 31 marca w górach (Alpy, Pireneje, Masyw Centralny, Jura, Wogezy, Korsyka)') and fr[0][5:]==LZ['FR'],(ok,op,ri[:220],z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/ramka_lu_fr_{VER.split()[-1]}.png')
        # fotoradary
        r=await pg.evaluate("""()=>{camCells.set('t708',{ok:true,next:0,list:Object.assign([{id:70801,lat:48.857,lon:2.352,dir:null,ms:'',avg:false,role:''},{id:70802,lat:52.368,lon:4.904,dir:null,ms:'',avg:false,role:''},
          {id:70803,lat:50.850,lon:4.352,dir:null,ms:'',avg:false,role:''},{id:70804,lat:49.612,lon:6.132,dir:null,ms:'',avg:false,role:''}],{rels:[]})});camRebuild();const ids=cams.map(c=>c.id).filter(i=>i>=70801&&i<=70804);camCells.delete('t708');camRebuild();return ids}""")
        t('warstwa fotoradarów: bez Paryża; Amsterdam, Bruksela, Luksemburg – są',r==[70802,70803,70804],r)
        await goto(pg,48.857,2.352,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        a=await pg.evaluate(SIG,[48.857,2.352,1]);c=await pg.evaluate(SIG,[52.368,4.904,2])
        t('okienko znaku: w Paryżu – bez fotoradaru, w Amsterdamie – „Za 250 m fotoradar”',(not a['on']) and c['on'] and c['t'].replace('\u00a0',' ')=='Za 250 m fotoradar',(a,c))
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await fix(pg,48.857,2.352,0,0);await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('czy są fotoradary')}");await pg.wait_for_timeout(400)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„czy są fotoradary?” w Paryżu: „We Francji korzystanie z ostrzeżeń o fotoradarach jest zakazane – aplikacja ich tu nie pokazuje.”',sp==['We Francji korzystanie z ostrzeżeń o fotoradarach jest zakazane – aplikacja ich tu nie pokazuje.'],sp)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # okienko przypomnienia – 5 nowych krajów, bez ucinania
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k in NEW:
                o=await pg.evaluate("(k)=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight}}",k)
                if o['clip']:bad.append(o)
                if k=='FR':await pg.screenshot(path=f'{OUT}/okienko_FR_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte dla Holandii, Belgii, Luksemburga, Danii i Francji',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
        # przed granicą Niemcy → Francja (Kehl → Strasburg)
        A=(48.565,7.95);B=(48.58,7.70)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],275,30);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Francja'))")
        t('przed granicą Niemcy → Francja: „Za … : Francja” · „Limity: 50 w zabudowie, 80 poza, 130 na autostradach (w deszczu 110). Fotoradary: bez ostrzeżeń (zakaz).”',
          ok and bd is not None and bd[1:]==['DE','FR'] and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 80 poza, 130 na autostradach (w deszczu 110). Fotoradary: bez ostrzeżeń (zakaz).',(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
