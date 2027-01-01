# Wersja 703: nowe kraje (Chorwacja, Włochy, Bośnia i Hercegowina, Serbia, Rumunia, Bułgaria) i pas morza przy brzegu: ctryAt dla miast i nadmorskich miejsc
# (Split, Wenecja, Konstanca, Hel, Neum), limity (limMw, limDefCtry), planer: Wrocław → Split (po A1) – „kraje: … → Słowenia → Chorwacja”, ramka z Chorwacją;
# Budapeszt → Warna – „kraje: Węgry → Rumunia → Bułgaria”, przy Rumunii i Bułgarii „Czas: o godzinę później niż w Polsce.”; przed granicą SI → HR – przypomnienie
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')
OUT='/tmp/shots/v703';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
PTS=[['Zagrzeb',45.815,15.982,'HR'],['Split (nad morzem)',43.508,16.440,'HR'],['Dubrownik',42.650,18.094,'HR'],['Neum',42.923,17.616,'BA'],['Sarajewo',43.856,18.413,'BA'],
     ['Belgrad',44.817,20.457,'RS'],['Bukareszt',44.427,26.103,'RO'],['Konstanca (nad morzem)',44.173,28.638,'RO'],['Sofia',42.698,23.322,'BG'],['Warna',43.214,27.915,'BG'],
     ['Rzym',41.903,12.496,'IT'],['Wenecja (laguna)',45.438,12.336,'IT'],['Vipiteno',46.897,11.430,'IT'],['Hel (od 703 – pas morza)',54.608,18.801,'PL'],['Gdańsk',54.352,18.646,'PL'],
     ['Prisztina (Kosowo – poza; od 726 – w obrysach)',42.663,21.165,'XK' if str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=726 else None],['Saloniki (Grecja – poza; od 720 – w obrysach)',40.640,22.944,'GR' if str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=720 else None],['Bałtyk',55.0,17.0,None],['Kaliningrad',54.71,20.51,None]]
SPLIT=[(51.10,17.03),(48.21,16.37),(46.06,14.51),(45.81,15.98),(45.49,15.55),(44.55,15.37),(44.12,15.45),(43.51,16.44)]
VARNA=[(47.50,19.04),(46.19,21.31),(44.43,26.10),(43.21,27.92)]
ZC="()=>({sum:($('zginfo').querySelector('summary')||{}).textContent||'',C:[...$('zginfo').querySelectorAll('.zgC')].map(c=>[...c.children].map(x=>x.textContent))})"
async def plan(pg,P,dep=None):
    K['SC']['P']=P;K['SC']['P2']=None;a=P[0];bb=P[-1]
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("(d)=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value=d||'';showPlanner()}",dep or '');await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
    for _ in range(100):
        if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("(P)=>P.map(([n,la,lo,e])=>{const k=ctryAt(la,lo);return k===e?null:[n,k,e]}).filter(Boolean)",PTS)
        if r and len(r)>3:
            t(f'ctryAt: {len(PTS)} miejsc w nowych krajach i nad morzem',False,r);await b.close();t.end();return
        t(f'ctryAt: {len(PTS)} miejsc w nowych krajach i nad morzem (Split, Wenecja, Konstanca, Hel, Neum…)',r==[],r)
        q=await pg.evaluate("()=>[limMw('HR','A1'),limMw('IT','A4'),limMw('BA','A1'),limMw('RS','A1'),limMw('RO','A1'),limMw('BG','A1'),limDefCtry('RS','pr',false),limDefCtry('BA','pr',false),limDefCtry('HR','pr',false),CTRY_NM.HR,CTRY_GEN.BA]")
        t('limity: autostrada HR/IT/BA/RS/RO 130, BG 140; poza zabudową RS i BA 80, HR 90; nazwy „Chorwacja”, „Bośni i Hercegowiny”',q==[130,130,130,130,130,140,80,80,90,'Chorwacja','Bośni i Hercegowiny'],q)
        ok=await plan(pg,SPLIT,f'{datetime.date.today().year+1}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(ZC)
        hr=[c for c in z['C'] if c and c[0]=='Chorwacja']
        t('Wrocław → Split: „kraje: Polska → Czechy → Austria → Słowenia → Chorwacja”, w ramce Chorwacja – limity i alkohol',
          ok and ' · kraje: Polska → Czechy → Austria → Słowenia → Chorwacja' in ri and z['sum']=='Przepisy za granicą: Czechy, Austria, Słowenia, Chorwacja' and bool(hr)
          and hr[0][1]=='Limity prędkości: 50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach.' and hr[0][2]=='Alkohol: limit 0,5 ‰ (kierowcy do 24 lat – 0,0 ‰).',(ok,ri[:220],z))
        ok=await plan(pg,VARNA,f'{datetime.date.today().year+1}-07-15T10:00')
        ri=await pg.evaluate("()=>$('rinfo').textContent");z=await pg.evaluate(ZC)
        ro=[c for c in z['C'] if c and c[0]=='Rumunia'];bg=[c for c in z['C'] if c and c[0]=='Bułgaria']
        t('Budapeszt → Warna: „kraje: Węgry → Rumunia → Bułgaria”, przy Rumunii i Bułgarii „Czas: o godzinę później niż w Polsce.”, alkohol w Rumunii 0,0 ‰',
          ok and ' · kraje: Węgry → Rumunia → Bułgaria' in ri and bool(ro) and bool(bg) and 'Czas: o godzinę później niż w Polsce.' in ro[0] and 'Czas: o godzinę później niż w Polsce.' in bg[0]
          and 'Alkohol: 0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.' in ro[0] and 'Alkohol: limit 0,5 ‰.' in bg[0],(ok,ri[:220],z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/ramka_ro_bg_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # przed granicą Słowenia → Chorwacja
        A=(45.85,15.62);B=(45.82,15.95)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],100,30);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Chorwacja'))")
        t('przed granicą Słowenia → Chorwacja: „Za … km: Chorwacja” · limity Chorwacji',ok and bd is not None and bd[1:]==['SI','HR'] and len(L)==1 and L[0]['t2']==('Limity: 50 w zabudowie, 90 poza, 130 na autostradach.' if (int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0)>=705 else 'Limity prędkości: 50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach.'),(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
