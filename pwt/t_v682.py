# Wersja 682: e-winieta – planer: płatna (klasa „toll” z serwera tras) droga D… / R… (Czechy, Słowacja) – notatka z oficjalnymi sklepami (edalnice.cz, eznamka.sk);
# M… na Węgrzech – e-matrica; polskie A4 (płatna), płatna M1 na Białorusi, bezpłatna chorwacka D8 – bez notatki; kilka dróg – „płatnymi drogami D1 i R1”
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')
OUT='/tmp/shots/v682';os.makedirs(OUT,exist_ok=True)
SC={}
def L(R):return sum(math.hypot((R[i][0]-R[i-1][0])*111195,(R[i][1]-R[i-1][1])*111195*math.cos(math.radians(R[i][0]))) for i in range(1,len(R)))
def route(a,b,steps):
    R=[(a[0]+(b[0]-a[0])*k/20,a[1]+(b[1]-a[1])*k/20) for k in range(21)];co=[[y,x] for x,y in R];d=L(R);n=len(steps)
    st=[{'maneuver':{'type':'depart','location':co[0]},'name':'Start','ref':'','distance':0,'duration':0,'intersections':[{'location':co[0],'classes':[]}]}]
    for i,(ref,toll) in enumerate(steps):
        p=co[min(19,1+i*(18//max(1,n)))]
        st.append({'maneuver':{'type':'continue','modifier':'straight','location':p},'name':'','ref':ref,'distance':d/n,'duration':d/n/25,
                   'intersections':[{'location':p,'classes':(['toll','motorway'] if toll else ['motorway'])},{'location':p,'classes':(['toll','motorway'] if toll else ['motorway'])}]})
    st.append({'maneuver':{'type':'arrive','location':co[-1]},'name':'','ref':'','distance':0,'duration':0,'intersections':[{'location':co[-1],'classes':[]}]})
    return {'code':'Ok','routes':[{'geometry':{'type':'LineString','coordinates':co},'distance':d,'duration':d/25,'legs':[{'steps':st}]}]}
async def osrm(rt,req):
    await rt.fulfill(status=200,content_type='application/json',body=json.dumps(route(SC['a'],SC['b'],SC['st'])))
CASES=[('Czechy – D1 (płatna)',(50.44,16.24),(50.40,16.15),[('',False),('D1',True)],
        'Trasa prowadzi płatną drogą D1 za granicą – w Czechach i na Słowacji potrzebna jest e‑winieta, kupiona przed wjazdem na płatny odcinek. Oficjalne sklepy: edalnice.cz (Czechy), eznamka.sk (Słowacja).'),
       ('Słowacja – D1 i R1',(49.30,19.95),(49.10,20.10),[('D1',True),('R1;E 50',True)],
        'Trasa prowadzi płatnymi drogami D1 i R1 za granicą – w Czechach i na Słowacji potrzebna jest e‑winieta, kupiona przed wjazdem na płatny odcinek. Oficjalne sklepy: edalnice.cz (Czechy), eznamka.sk (Słowacja).'),
       ('Polska – A4 (płatna)',(50.20,19.30),(50.05,19.80),[('A4',True)],''),
       ('Węgry – M1 (płatna)',(47.55,18.80),(47.50,19.04),[('M1',True)],
        'Na Węgrzech (autostrada M1) potrzebna jest e‑winieta (e‑matrica), kupiona przed wjazdem na autostradę.'),
       ('Białoruś – M1 (płatna)',(52.08,23.80),(52.10,24.10),[('M1',True)],''),
       ('Chorwacja – D8 (bez opłat)',(45.30,14.40),(45.20,14.60),[('D8',False)],'')]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=50.44,lon=16.24,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        first=True
        for nm,a,bb,steps,exp in CASES:
            SC.update(a=a,b=bb,st=steps)
            await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=400)
            await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('vginfo')&&($('vginfo').textContent='');showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
            ok=False
            for _ in range(80):
                if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):ok=True;break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(300)
            v=await pg.evaluate("()=>{const e=$('vginfo');return e?{t:[...e.childNodes].filter(n=>!(n.nodeType===1&&n.tagName==='BUTTON')).map(n=>n.textContent).join(''),a:[...e.querySelectorAll('a')].map(x=>[x.textContent,x.href,x.target,x.rel]),vis:getComputedStyle(e).display!=='none'}:null}")   # bez przycisku z 685
            ri=await pg.evaluate("()=>$('rinfo').textContent")
            if first and not (v and v['t']==exp):
                t(f'{nm}: notatka o e-winiecie',False,(ok,v,ri));await b.close();t.end();return
            first=False
            good=ok and v is not None and v['t']==exp and (v['vis']==bool(exp))
            if 'edalnice' in exp:good=good and v['a']==[['edalnice.cz','https://edalnice.cz/','_blank','noopener'],['eznamka.sk','https://eznamka.sk/','_blank','noopener']]
            t(f'{nm}: '+('notatka „…'+exp[-60:]+'”' if exp else 'bez notatki')+(' (w opisie trasy nadal „odcinki płatne”)' if 'A4' in nm else ''),good and ('A4' not in nm or 'odcinki płatne' in ri),(ok,v,ri[:200]))
            if 'D1' in nm and 'Czechy' in nm:await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        SC.update(a=(50.44,16.24),b=(50.40,16.15),st=[('D1',True)])
        await goto(pg,50.44,16.24,hd=90,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel nocą',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",[50.40,16.15])
        for _ in range(80):
            if await pg.evaluate("()=>!!($('vginfo')&&$('vginfo').textContent)"):break
            await pg.wait_for_timeout(250)
        k=await pg.evaluate("""()=>{const r=[];for(const k of [$('vginfo'),$('vginfo').querySelector('a'),$('vginfo').querySelector('b')]){let e=k,bg='rgba(0, 0, 0, 0)';while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
          const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
          const a=Y(P(c)),b=Y(P(bg));r.push(Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100)}return r}""")
        await pg.screenshot(path=f'{OUT}/plan_night_{VER.split()[-1]}.png')
        t('w nocy czytelna (tekst, wyróżnienie i linki – kontrast ≥ 4,5)',all(x>=4.5 for x in k),k)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
