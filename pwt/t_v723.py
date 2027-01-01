# Wersja 723: Czarnogóra i Albania – ctryAt (miasta i wybrzeża, Kosowo nadal poza obsługiwanymi); limity (limMw AL 110, ME – bez znaku; limDefCtry AL poza
# zabudową 80, w zabudowie i na osiedlach 40, ME 80 / 50), buildSP („AL:urban” 40, „ME:rural” 80); planer Dubrownik → Kotor (lipiec) – „kraje: Chorwacja
# → Czarnogóra”, Czarnogóra bez Zielonej Karty; Podgorica → Tirana (styczeń) – „kraje: Czarnogóra → Albania”, Albania z Zieloną Kartą i oponami, Czarnogóra
# z oponami od 15 listopada; okienko przypomnienia nie jest ucięte (320×568, 390×844); przed granicą Czarnogóra → Albania (Hani i Hotit) – „Potrzebna
# Zielona Karta.”
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v723.html');VER=os.environ.get('VER','wersja 723')
OUT='/tmp/shots/v723';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('\nasync def main(');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
N726=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=726   # od 726 – Kosowo w obrysach
PTS=[['Podgorica',42.441,19.263,'ME'],['Kotor (nad zatoką)',42.425,18.771,'ME'],['Budva (nad morzem)',42.287,18.840,'ME'],['Bar (nad morzem)',42.093,19.100,'ME'],['Żabljak',43.154,19.123,'ME'],
     ['Tirana',41.327,19.819,'AL'],['Szkodra',42.068,19.512,'AL'],['Durrës (nad morzem)',41.324,19.452,'AL'],['Wlora (nad morzem)',40.466,19.490,'AL'],['Saranda (nad morzem)',39.875,20.005,'AL'],
     ['Korcza',40.618,20.781,'AL'],['Prisztina (Kosowo – poza; od 726 – w obrysach)',42.663,21.166,'XK' if N726 else None],['Prizren (Kosowo – poza; od 726 – w obrysach)',42.213,20.740,'XK' if N726 else None],['Dubrownik (HR)',42.650,18.094,'HR'],['Trebinje (BA)',42.712,18.344,'BA'],
     ['Ochryda (MK)',41.117,20.802,'MK'],['Morze Adriatyckie',42.0,18.0,None]]
DK=[(42.65,18.09),(42.56,18.27),(42.47,18.45),(42.45,18.53),(42.51,18.69),(42.42,18.77)]
PT=[(42.44,19.26),(42.37,19.33),(42.32,19.44),(42.07,19.51),(41.33,19.82)]
NEW=['ME','AL']
GC='Zielona Karta: potrzebna – bez niej polskie OC tu nie wystarcza i na granicy trzeba kupić ubezpieczenie graniczne; Zieloną Kartę wystawia ubezpieczyciel OC – warto zamówić ją przed wyjazdem.'
MEL='Limity prędkości: 50 w zabudowie, 80 poza, 100 na drogach ekspresowych, na odcinku autostrady według znaków.'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w Czarnogórze, Albanii i poza obsługiwanymi',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc – Czarnogóra, Albania (z wybrzeżem), Kosowo poza obsługiwanymi, sąsiedzi (Dubrownik, Trebinje, Ochryda)',r==[],r)
        q=await pg.evaluate("""()=>[limMw('AL','A1'),limMw('ME','A1'),limDefCtry('AL','pr',false,41.5,19.8),limDefCtry('AL','pr',true,41.33,19.82),limDefCtry('AL','rs',false,41.33,19.82),
          limDefCtry('ME','pr',false,42.6,19.3),limDefCtry('ME','pr',true,42.44,19.26),CTRY_NM.ME,CTRY_NM.AL,CTRY_GEN.ME,CTRY_GEN.AL]""")
        t('limity: autostrada bez tagu AL 110, ME – bez znaku; AL poza zabudową 80, w zabudowie i na osiedlach 40; ME 80 i 50; „Czarnogóra”, „Albania”, „Czarnogóry”, „Albanii”',
          q==[110,None,80,40,40,80,50,'Czarnogóra','Albania','Czarnogóry','Albanii'],q)
        q=await pg.evaluate("""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
          return buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'A1'},geometry:g(41.60,19.70)},{type:'way',id:2,tags:{highway:'motorway',ref:'A1'},geometry:g(42.55,19.35)},
            {type:'way',id:3,tags:{highway:'residential',maxspeed:'AL:urban'},geometry:g(41.33,19.82)},{type:'way',id:4,tags:{highway:'secondary',maxspeed:'ME:rural'},geometry:g(42.70,19.40)}]},42,19.5).map(e=>e.v)}""")
        t('buildSP: autostrada bez tagu w Albanii 110, w Czarnogórze – bez limitu; „AL:urban” 40, „ME:rural” 80',q==[110,None,40,80],q)
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,DK,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        me=[c for c in z['C'] if c and c[0]=='Czarnogóra']
        t('Dubrownik → Kotor (lipiec): „kraje: Chorwacja → Czarnogóra”, Czarnogóra – limity i alkohol 0,3 ‰, bez Zielonej Karty',
          ok and ' · kraje: Chorwacja → Czarnogóra' in ri and z['sum']=='Przepisy za granicą: Chorwacja, Czarnogóra' and bool(me) and me[0]==['Czarnogóra',MEL,'Alkohol: limit 0,3 ‰.'],(ok,ri[:220],z))
        ok=await Q['plan'](pg,PT,f'{nx}-01-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC'])
        me=[c for c in z['C'] if c and c[0]=='Czarnogóra'];al=[c for c in z['C'] if c and c[0]=='Albania']
        t('Podgorica → Tirana (styczeń): „kraje: Czarnogóra → Albania”; Albania – limity (40 w zabudowie), Zielona Karta, alkohol 0,1 ‰, opony albo łańcuchy; Czarnogóra – opony od 15 listopada',
          ok and ' · kraje: Czarnogóra → Albania' in ri and z['sum']=='Przepisy za granicą: Czarnogóra, Albania' and bool(me) and bool(al)
          and al[0]==['Albania','Limity prędkości: 40 w zabudowie, 80 poza (na głównych drogach 90), 90 na drogach ekspresowych, 110 na autostradach.',GC,'Alkohol: limit 0,1 ‰ – w praktyce zakaz alkoholu.',
                      'Opony zimowe: od listopada do kwietnia potrzebne opony zimowe albo łańcuchy w aucie, zwłaszcza w górach.']
          and me[0]==['Czarnogóra',MEL,'Alkohol: limit 0,3 ‰.','Opony zimowe: od 15 listopada do końca marca przy warunkach zimowych opony zimowe albo łańcuchy, a na części dróg w górach opony zimowe niezależnie od pogody.'],(ok,ri[:220],z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/ramka_me_al_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k in NEW:
                o=await pg.evaluate("(k)=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight}}",k)
                if o['clip']:bad.append(o)
                if k=='AL':await pg.screenshot(path=f'{OUT}/okienko_AL_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte dla Czarnogóry i Albanii',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
        A=(42.37,19.33);B=(42.20,19.48)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],145,20);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Albania'))")
        t('przed granicą Czarnogóra → Albania (Hani i Hotit): „Za … : Albania” · „Limity: 40 w zabudowie, 80–90 poza, 110 na autostradach. Potrzebna Zielona Karta.”',
          ok and bd is not None and bd[1:]==['ME','AL'] and len(L)==1 and L[0]['t2']=='Limity: 40 w zabudowie, 80–90 poza, 110 na autostradach. Potrzebna Zielona Karta.',(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
