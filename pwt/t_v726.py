# Wersja 726: Kosowo – ctryAt (miasta, sąsiedzi); limity (limMw 130, limDefCtry 80 / 50); planer Skopje → Prisztina – „kraje: Macedonia Północna → Kosowo”,
# ramka: Kosowo – limity, „Ubezpieczenie:” (poza systemem Zielonej Karty) i „Uwaga:” (wjazd do Serbii), bez alkoholu i opon; karta trasy – „Zielona Karta”
# i „Ubezpieczenie graniczne”; Prisztina → Nisz – tylko „Ubezpieczenie graniczne”; Belgrad → Nisz – bez znaczków; okienko przypomnienia nie jest ucięte
# (320×568, 390×844); jazda przez granicę Kosowo → Serbia – „Serbia może nie wpuścić z Kosowa…”, Macedonia Północna → Kosowo – „Potrzebne ubezpieczenie graniczne.”
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v726.html');VER=os.environ.get('VER','wersja 726')
OUT='/tmp/shots/v726';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('\nasync def main(');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
PTS=[['Prisztina',42.663,21.166,'XK'],['Prizren',42.213,20.740,'XK'],['Peć',42.659,20.288,'XK'],['Dżakowica',42.380,20.431,'XK'],['Mitrowica',42.891,20.866,'XK'],['Ferizaj',42.370,21.155,'XK'],
     ['Gnjilane',42.464,21.469,'XK'],['Nisz (RS)',43.321,21.896,'RS'],['Nowy Pazar (RS)',43.137,20.512,'RS'],['Vranje (RS)',42.551,21.900,'RS'],['Preševo (RS)',42.309,21.649,'RS'],
     ['Skopje (MK)',41.996,21.431,'MK'],['Tetowo (MK)',42.010,20.971,'MK'],['Kukës (AL)',42.077,20.421,'AL'],['Rožaje (ME)',42.841,20.166,'ME']]
SK=[(42.00,21.43),(42.08,21.36),(42.151,21.296),(42.25,21.24),(42.37,21.155),(42.50,21.15),(42.663,21.166)]   # Skopje → Hani i Elezit → Ferizaj → Prisztina
PN=[(42.663,21.166),(42.80,21.18),(42.911,21.193),(43.00,21.22),(43.096,21.259),(43.140,21.271),(43.234,21.588),(43.321,21.896)]   # Prisztina → Merdare → Nisz
BN=[(44.79,20.45),(44.27,20.92),(43.90,21.38),(43.58,21.33),(43.32,21.90)]   # Belgrad → Nisz (tylko Serbia)
XKL='Limity prędkości: 50 w zabudowie, 80 poza, 110 na drogach ekspresowych, 130 na autostradach.'
INS='Ubezpieczenie: Kosowo nie należy do systemu Zielonej Karty – polskie OC i Zielona Karta tu nie działają; na granicy trzeba kupić ubezpieczenie graniczne.'
WRN='Uwaga: Serbia nie uznaje przejść granicznych Kosowa – po wjeździe do Kosowa z Albanii, Macedonii Północnej albo Czarnogóry wjazd z Kosowa do Serbii może być niemożliwy.'
CH="""()=>[...$('altlist').querySelectorAll('.alt')].map(a=>[...a.querySelectorAll('.tg.toll')].map(x=>[x.textContent,x.getAttribute('title')]))"""
async def drive(p,A,B,hd,name,t,exp2):
    br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
    await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
    bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
    if bd:
        for dd in range(0,bd[0]-300,40):
            q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
            await fix(pg,q[0],q[1],hd,20);await pg.wait_for_timeout(25)
        await pg.wait_for_timeout(400)
    L=await pg.evaluate("(n)=>(window.__ts||[]).filter(x=>x.t1.includes(n))",name)
    err=[l for l in logs if 'pageerror' in l]
    await br.close()
    return ok,bd,L,err
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w Kosowie i obok',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc – Kosowo (Prisztina, Prizren, Peć, Dżakowica, Mitrowica, Ferizaj, Gnjilane) i sąsiedzi (Serbia, Macedonia Północna, Albania, Czarnogóra)',r==[],r)
        q=await pg.evaluate("""()=>[limMw('XK','R7'),limDefCtry('XK','pr',false,42.6,21.0),limDefCtry('XK','pr',true,42.663,21.166),CTRY_NM.XK,CTRY_GEN.XK,!!ALC_C.XK,!!WT_C.XK,!!GC_C.XK,Object.keys(INS_C).join(),Object.keys(WARN_C).join()]""")
        t('limity: autostrada bez tagu 130, poza zabudową 80, w zabudowie 50; „Kosowo”, „Kosowa”; bez wiersza o alkoholu i oponach; poza Zieloną Kartą – ubezpieczenie graniczne i uwaga (tylko Kosowo)',
          q==[130,80,50,'Kosowo','Kosowa',False,False,False,'XK','XK'],q)
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,SK,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(Q['ZC']);ch=await pg.evaluate(CH)
        xk=[c for c in z['C'] if c and c[0]=='Kosowo']
        t('Skopje → Prisztina (lipiec): „kraje: Macedonia Północna → Kosowo”; Kosowo – limity, „Ubezpieczenie:” i „Uwaga:” (bez alkoholu i opon)',
          ok and ' · kraje: Macedonia Północna → Kosowo' in ri and z['sum']=='Przepisy za granicą: Macedonia Północna, Kosowo' and bool(xk) and xk[0]==['Kosowo',XKL,INS,WRN],(ok,ri[:220],z))
        t('karta trasy: „Zielona Karta” (Macedonia Północna) i „Ubezpieczenie graniczne” (Kosowo)',
          ch==[[['Zielona Karta','Zielona Karta: Macedonia Północna'],['Ubezpieczenie graniczne','Ubezpieczenie graniczne: Kosowo']]],ch)
        g=await pg.evaluate("()=>{const a=[...$('altlist').querySelectorAll('.alt .tg.toll')].map(x=>x.getBoundingClientRect());const c=$('altlist').querySelector('.alt');const cr=c?c.getBoundingClientRect():null;return {a:a.map(r=>[Math.round(r.left),Math.round(r.right),Math.round(r.top)]),c:cr&&[Math.round(cr.left),Math.round(cr.right)]}}")
        t('znaczki mieszczą się w karcie (390 px)',g['c'] is not None and all(x[0]>=g['c'][0]-1 and x[1]<=g['c'][1]+1 for x in g['a']),g)
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/karta_skopje_prisztina_{VER.split()[-1]}.png')
        await pg.evaluate("()=>$('zginfo').scrollIntoView({block:'center'})");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/ramka_kosowo_{VER.split()[-1]}.png')
        ok=await Q['plan'](pg,PN,f'{nx}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");ch=await pg.evaluate(CH)
        t('Prisztina → Nisz: „kraje: Kosowo → Serbia”, tylko „Ubezpieczenie graniczne”',ok and ' · kraje: Kosowo → Serbia' in ri and ch==[[['Ubezpieczenie graniczne','Ubezpieczenie graniczne: Kosowo']]],(ok,ri[:220],ch))
        ok=await Q['plan'](pg,BN,f'{nx}-07-15T10:00')
        ch=await pg.evaluate(CH);z=await pg.evaluate(Q['ZC'])
        t('Belgrad → Nisz (tylko Serbia): bez znaczków, w ramce bez „Ubezpieczenie:” i „Uwaga:”',ok and ch==[[]] and z['sum']=='Przepisy za granicą: Serbia' and not any('Ubezpieczenie:' in x or 'Uwaga:' in x for c in z['C'] for x in c),(ok,ch,z))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k,f in (('XK',None),('RS','XK')):
                o=await pg.evaluate("([k,f])=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k,f),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight}}",[k,f])
                if o['clip']:bad.append(o)
                await pg.screenshot(path=f'{OUT}/okienko_{k}_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte (Kosowo; Kosowo → Serbia)',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
        A=(42.85,21.19);B=(43.08,21.265)   # Kosowo → Serbia (okolice Merdare), na północ – granica ok. 13 km od startu
        hd=(math.degrees(math.atan2((B[1]-A[1])*math.cos(math.radians(A[0])),B[0]-A[0]))+360)%360
        ok,bd,L,err=await drive(p,A,B,hd,'Serbia',t,None)
        t('przed granicą Kosowo → Serbia: „Za … : Serbia” · „Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Serbia może nie wpuścić z Kosowa.”',
          ok and bd is not None and bd[1:]==['XK','RS'] and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Serbia może nie wpuścić z Kosowa.',(ok,bd,L))
        t('bez błędów strony (jazda do Serbii)',not err,err[:3])
        A=(42.08,21.36);B=(42.25,21.24)   # Macedonia Północna → Kosowo (Hani i Elezit), na północny zachód
        hd=(math.degrees(math.atan2((B[1]-A[1])*math.cos(math.radians(A[0])),B[0]-A[0]))+360)%360
        ok,bd,L,err=await drive(p,A,B,hd,'Kosowo',t,None)
        t('przed granicą Macedonia Północna → Kosowo: „Za … : Kosowo” · „Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Potrzebne ubezpieczenie graniczne.”',
          ok and bd is not None and bd[1:]==['MK','XK'] and len(L)==1 and L[0]['t2']=='Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Potrzebne ubezpieczenie graniczne.',(ok,bd,L))
        t('bez błędów strony (jazda do Kosowa)',not err,err[:3])
    t.end()
asyncio.run(main())
