# Wersja 720: Grecja i Macedonia Północna – ctryAt (miasta, wybrzeża, wyspy: Kreta, Rodos, Korfu) i poza obsługiwanymi (Albania, Kosowo, Turcja, Czarnogóra,
# morza); limity (limMw GR i MK 130; limDefCtry GR 90, MK poza zabudową – bez znaku, w zabudowie 50), buildSP („GR:rural” 90, „MK:urban” 50, autostrady bez tagu
# 130); planer Wrocław → Skopje → Saloniki (styczeń) – „kraje: Polska → Słowacja → Węgry → Serbia → Macedonia Północna → Grecja”, Macedonia Północna
# z Zieloną Kartą i oponami od 15 listopada, Grecja z łańcuchami i czasem; Sofia → Saloniki (lipiec) – „kraje: Bułgaria → Grecja”, ramka zwinięta;
# okienko przypomnienia nie jest ucięte (320×568, 390×844); przed granicą Serbia → Macedonia Północna (Preszewo → Tabanowce) – „Potrzebna Zielona Karta.”
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v720.html');VER=os.environ.get('VER','wersja 720')
OUT='/tmp/shots/v720';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('\nasync def main(');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
N723=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=723   # od 723 – Czarnogóra i Albania w obrysach
N726=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=726   # od 726 – Kosowo w obrysach
N732=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=732   # od 732 – Grecja: w zabudowie 30 (od 1 I 2026)
GRL=('Limity prędkości: 30 w zabudowie (na ulicach z co najmniej 2 pasami w jednym kierunku – 50), 90 poza, 110 na drogach ekspresowych, 130 na autostradach.' if N732 else 'Limity prędkości: 50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach.')
PTS=[['Ateny',37.984,23.728,'GR'],['Saloniki (nad morzem)',40.640,22.944,'GR'],['Patras (nad morzem)',38.246,21.735,'GR'],['Joannina',39.665,20.853,'GR'],['Larisa',39.639,22.419,'GR'],
     ['Heraklion (Kreta)',35.339,25.144,'GR'],['Rodos (wyspa)',36.434,28.217,'GR'],['Korfu (wyspa)',39.624,19.921,'GR'],['Aleksandropolis',40.849,25.874,'GR'],
     ['Skopje',41.998,21.425,'MK'],['Ochryda',41.117,20.802,'MK'],['Bitola',41.031,21.334,'MK'],['Kumanowo',42.132,21.714,'MK'],['Nisz (RS)',43.320,21.896,'RS'],['Sofia (BG)',42.698,23.322,'BG'],
     ['Tirana (Albania – poza; od 723 – w obrysach)',41.327,19.819,'AL' if N723 else None],['Prisztina (Kosowo – poza; od 726 – w obrysach)',42.663,21.166,'XK' if N726 else None],['Stambuł (poza)',41.008,28.978,None],['Podgorica (Czarnogóra – poza; od 723 – w obrysach)',42.441,19.263,'ME' if N723 else None],
     ['Morze Egejskie',38.5,25.0,None],['Morze Jońskie',38.5,19.0,None]]
WG=[(51.10,17.03),(50.26,19.02),(49.50,18.97),(49.22,18.74),(47.50,19.04),(46.25,20.15),(44.79,20.45),(43.32,21.90),(43.00,21.95),(42.55,21.90),(42.31,21.65),(42.21,21.70),(42.13,21.71),(42.00,21.43),(41.72,21.78),(41.14,22.50),(41.11,22.56),(40.64,22.94)]
SG=[(42.70,23.32),(42.02,23.10),(41.42,23.35),(41.39,23.37),(41.08,23.55),(40.64,22.94)]
NEW=['GR','MK']
GC='Zielona Karta: potrzebna – bez niej polskie OC tu nie wystarcza i na granicy trzeba kupić ubezpieczenie graniczne; Zieloną Kartę wystawia ubezpieczyciel OC – warto zamówić ją przed wyjazdem.'
CZ='Czas: o godzinę później niż w Polsce.'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w Grecji, Macedonii Północnej i poza obsługiwanymi',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc – Grecja (z wybrzeżem, Kretą, Rodos, Korfu), Macedonia Północna, poza obsługiwanymi (Albania, Kosowo, Turcja, Czarnogóra, morza)',r==[],r)
        q=await pg.evaluate("""()=>[limMw('GR','A1'),limMw('MK','A1'),limDefCtry('GR','pr',false,40,22),limDefCtry('MK','pr',false,41.5,21.5),limDefCtry('MK','pr',true,42,21.4),limDefCtry('GR','rs',false,40,22),
          CTRY_NM.GR,CTRY_NM.MK,CTRY_GEN.GR,CTRY_GEN.MK]""")
        t('limity: autostrada bez tagu GR i MK 130; poza zabudową GR 90, MK – bez znaku (80 albo 90), w zabudowie 50; „Grecja”, „Macedonia Północna”, „Grecji”, „Macedonii Północnej”',
          q==[130,130,90,None,50,30 if N732 else 50,'Grecja','Macedonia Północna','Grecji','Macedonii Północnej'],q)   # 732: ulica osiedlowa w Grecji – 30
        q=await pg.evaluate("""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
          return buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'A1'},geometry:g(40.20,22.50)},{type:'way',id:2,tags:{highway:'motorway',ref:'A1'},geometry:g(41.60,21.90)},
            {type:'way',id:3,tags:{highway:'secondary',maxspeed:'GR:rural'},geometry:g(39.60,22.40)},{type:'way',id:4,tags:{highway:'residential',maxspeed:'MK:urban'},geometry:g(42.00,21.43)}]},41,22).map(e=>e.v)}""")
        t('buildSP: autostrada bez tagu w Grecji i Macedonii Północnej 130; „GR:rural” 90, „MK:urban” 50',q==[130,130,90,50],q)
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,WG,f'{nx}-01-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        op=await pg.evaluate("()=>{const d=$('zginfo').querySelector('details');return !!(d&&d.open)}")
        mk=[c for c in z['C'] if c and c[0]=='Macedonia Północna'];gr=[c for c in z['C'] if c and c[0]=='Grecja']
        t('Wrocław → Skopje → Saloniki (styczeń): „kraje: Polska → Słowacja → Węgry → Serbia → Macedonia Północna → Grecja”; Macedonia Północna – limity, Zielona Karta, alkohol, opony',
          ok and op and ' · kraje: Polska → Słowacja → Węgry → Serbia → Macedonia Północna → Grecja' in ri and z['sum']=='Przepisy za granicą: Słowacja, Węgry, Serbia, Macedonia Północna, Grecja'
          and bool(mk) and mk[0]==['Macedonia Północna','Limity prędkości: 50 w zabudowie, poza nią 80 albo 90 (według znaków), 110 na drogach ekspresowych, 130 na autostradach.',GC,
                                   'Alkohol: limit 0,5 ‰ (prawo jazdy krócej niż 2 lata i kierowcy zawodowi – 0,0 ‰).',
                                   'Opony zimowe: od 15 listopada do 15 marca obowiązkowe opony zimowe (co najmniej 4 mm bieżnika) albo letnie z łańcuchami w aucie.'],(ok,op,ri[:240],z))
        t('Grecja (styczeń): limity, alkohol 0,5 ‰ (początkujący 0,2 ‰), łańcuchy przy śniegu i lodzie, „Czas: o godzinę później”; Zielona Karta tylko przy Macedonii Północnej',
          bool(gr) and gr[0]==['Grecja',GRL,'Alkohol: limit 0,5 ‰ (początkujący i kierowcy zawodowi – 0,2 ‰).',
                               'Opony zimowe: nie ma ogólnego obowiązku; przy śniegu lub lodzie na drodze, a od października do kwietnia także tam, gdzie zarządzą to władze, potrzebne łańcuchy albo opony zimowe.',CZ]
          and sum(1 for c in z['C'] for x in c if x.startswith('Zielona Karta:'))==1,z)
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;const c=[...e.querySelectorAll('.zgC')].find(x=>x.firstChild&&x.firstChild.textContent==='Macedonia Północna');if(c)c.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/ramka_mk_gr_{VER.split()[-1]}.png')
        ok=await Q['plan'](pg,SG,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        op=await pg.evaluate("()=>{const d=$('zginfo').querySelector('details');return !!(d&&d.open)}")
        gr=[c for c in z['C'] if c and c[0]=='Grecja']
        t('Sofia → Kulata → Saloniki (lipiec): „kraje: Bułgaria → Grecja”, ramka zwinięta, Grecja bez opon zimowych',
          ok and not op and ' · kraje: Bułgaria → Grecja' in ri and z['sum']=='Przepisy za granicą: Bułgaria, Grecja' and bool(gr)
          and gr[0]==['Grecja',GRL,'Alkohol: limit 0,5 ‰ (początkujący i kierowcy zawodowi – 0,2 ‰).',CZ],(ok,op,ri[:220],z))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k in NEW:
                o=await pg.evaluate("(k)=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight}}",k)
                if o['clip']:bad.append(o)
                if k=='MK':await pg.screenshot(path=f'{OUT}/okienko_MK_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte dla Grecji i Macedonii Północnej',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
        A=(42.40,21.68);B=(42.13,21.71)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],175,25);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Macedonia'))")
        t('przed granicą Serbia → Macedonia Północna (Preszewo → Tabanowce): „Za … : Macedonia Północna” · „Limity: 50 w zabudowie, 80–90 poza, 130 na autostradach. Potrzebna Zielona Karta.”',
          ok and bd is not None and bd[1:]==['RS','MK'] and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 80–90 poza, 130 na autostradach. Potrzebna Zielona Karta.',(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
