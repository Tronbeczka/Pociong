# Wersja 698: planer – ramka „Przepisy za granicą”: Racibórz → Wiedeń w styczniu – Czechy i Austria (po kolei) z limitami i oponami zimowymi, rozwinięta;
# w lipcu – zwinięta, same limity (dotknięcie rozwija); Kraków → Budapeszt – Słowacja z oponami, Węgry same limity; trasa krajowa – bez ramki;
# Suwałki → Kowno: 20 marca – Litwa z oponami, 5 kwietnia – bez; Szczecin → Berlin 1 listopada – Niemcy; usunięcie trasy czyści ramkę i notatkę
# o e-winiecie; noc – kontrast tekstu
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v698.html');VER=os.environ.get('VER','wersja 698')
OUT='/tmp/shots/v698';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
Y=datetime.date.today().year+1   # zawsze w przyszłości (godzina wyjazdu musi być późniejsza niż teraz)
LIM={'CZ':'50 w zabudowie, 90 poza, 130 na autostradach','AT':'50 w zabudowie, 100 poza, 130 na autostradach','SK':'50 w zabudowie, 90 poza, 130 na autostradach',
     'HU':'50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach','DE':'50 w zabudowie, 100 poza, na autostradach zwykle bez limitu (zalecane 130)',
     'LT':'50 w zabudowie, 90 poza, 130 na autostradach (od listopada do marca 110)'}
NM={'CZ':'Czechy','AT':'Austria','SK':'Słowacja','HU':'Węgry','DE':'Niemcy','LT':'Litwa'}
W={'CZ':'od 1 listopada do 31 marca obowiązkowe, gdy na drodze leży śnieg, lód lub szron albo można się ich spodziewać, a także na drogach ze znakiem „Zimní výbava”.',
   'AT':'od 1 listopada do 15 kwietnia obowiązkowe przy śniegu, błocie pośniegowym lub lodzie na drodze.',
   'DE':'obowiązkowe przy gołoledzi, śniegu, błocie pośniegowym lub szronie – z symbolem góry z płatkiem śniegu (3PMSF); samo oznaczenie M+S nie wystarcza.',
   'SK':'obowiązkowe, gdy na drodze leży warstwa śniegu, lód lub szron.',
   'LT':'od 10 listopada do 31 marca obowiązkowe, niezależnie od pogody.'}
# (nazwa, start, cel, kroki, wyjazd, kraje w ramce, kraje z zasadą zimową)
CASES=[('Racibórz → Wiedeń, 15 stycznia',(50.09,18.22),(48.21,16.37),[('',False),('D1',True)],f'{Y}-01-15T10:00',['CZ','AT'],['CZ','AT']),
       ('Racibórz → Wiedeń, 15 lipca',(50.09,18.22),(48.21,16.37),[('',False),('D1',True)],f'{Y}-07-15T10:00',['CZ','AT'],[]),
       ('Kraków → Budapeszt, 15 stycznia',(50.06,19.94),(47.50,19.04),[('',False)],f'{Y}-01-15T10:00',['SK','HU'],['SK']),
       ('Wrocław → Opole, 15 stycznia',(51.10,17.03),(50.67,17.93),[('',False)],f'{Y}-01-15T10:00',[],[]),
       ('Suwałki → Kowno, 20 marca',(54.10,22.93),(54.90,23.90),[('',False)],f'{Y}-03-20T10:00',['LT'],['LT']),
       ('Suwałki → Kowno, 5 kwietnia',(54.10,22.93),(54.90,23.90),[('',False)],f'{Y}-04-05T10:00',['LT'],[]),
       ('Szczecin → Berlin, 1 listopada',(53.43,14.55),(52.52,13.40),[('',False)],f'{Y}-11-01T10:00',['DE'],['DE'])]
VN=int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0
ALC={'CZ':'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.','SK':'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.','HU':'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.',
     'DE':'limit 0,5 ‰ (kierowcy do 21 lat i w okresie próbnym – 0,0 ‰).','AT':'limit 0,5 ‰ (początkujący – 0,1 ‰).','LT':'limit 0,4 ‰ (początkujący – 0,0 ‰).'}
LEZ={'DE':'w wielu miastach (m.in. Berlin, Monachium, Stuttgart, Kolonia, Frankfurt nad Menem) strefy ekologiczne (Umweltzone) – wjazd tylko z zieloną naklejką (Umweltplakette), także autem z Polski.'}   # od 709
def want(ks,ws):   # od 700 – zdanie o fotoradarach w Niemczech i Szwajcarii; od 702 – alkohol i (Litwa) różnica czasu; od 709 – strefy w miastach (Niemcy)
    out=[]
    for k in ks:
        L=[NM[k],'Limity prędkości: '+LIM[k]+'.']
        if VN>=700 and k in ('DE','CH'):L.append('Fotoradary: korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.')
        if VN>=702:L.append('Alkohol: '+ALC[k])
        if k in ws:L.append('Opony zimowe: '+W[k])
        if VN>=702 and k=='LT':L.append('Czas: o godzinę później niż w Polsce.')
        if VN>=709 and k in LEZ:L.append('Strefy w miastach: '+LEZ[k])
        out.append(L)
    return out
ZG="()=>{const e=$('zginfo');if(!e)return null;const d=e.querySelector('details');return {sum:d?d.querySelector('summary').textContent:'',open:d?d.open:null,C:[...e.querySelectorAll('.zgC')].map(c=>[...c.children].map(x=>x.textContent)),vis:getComputedStyle(e).display!=='none',ov:e.scrollWidth>e.clientWidth+1,sh:d?Math.round(d.querySelector('summary').getBoundingClientRect().height):0}}"
async def plan(pg,a,bb,dep,label='Cel testowy'):
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("(d)=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value=d;showPlanner()}",dep);await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:x[2],lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",[bb[0],bb[1],label])
    for _ in range(80):
        if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=50.09,lon=18.22,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        first=True
        for nm,a,bb,steps,dep,ks,ws in CASES:
            M['SC'].update(a=a,b=bb,st=steps)
            ok=await plan(pg,a,bb,dep)
            await pg.wait_for_timeout(300)
            v=await pg.evaluate(ZG);dt=await pg.evaluate("()=>planRoute.dt instanceof Date?planRoute.dt.toISOString().slice(0,10):null")
            if ks:good=ok and v is not None and dt==dep[:10] and v['sum']=='Przepisy za granicą: '+', '.join(NM[k] for k in ks) and v['open']==bool(ws) and v['C']==want(ks,ws) and v['vis'] and not v['ov'] and v['sh']>=44
            else:good=ok and v is not None and dt==dep[:10] and v['sum']=='' and v['C']==[] and not v['vis']
            if first and not good:
                t(f'{nm}: ramka „Przepisy za granicą”',False,(ok,dt,v));await b.close();t.end();return
            first=False
            t(f'{nm}: '+(('ramka „Przepisy za granicą: '+', '.join(NM[k] for k in ks)+'” – '+('rozwinięta, opony zimowe: '+', '.join(NM[k] for k in ws) if ws else 'zwinięta, same limity')) if ks else 'bez ramki'),good,(ok,dt,v))
            if nm.startswith('Racibórz') and ws:
                await pg.evaluate("()=>{const e=$('zginfo');e&&e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
                vg=await pg.evaluate("()=>$('vginfo').textContent")
                t('ta sama trasa: notatka o e-winiecie (D1) nad ramką',('e‑winieta' in vg) and await pg.evaluate("()=>!!($('vginfo').compareDocumentPosition($('zginfo'))&Node.DOCUMENT_POSITION_FOLLOWING)"),vg[:80])
                await pg.evaluate("()=>clearRoute()");await pg.wait_for_timeout(300)
                c=await pg.evaluate("()=>({z:$('zginfo').textContent,v:$('vginfo').textContent,a:$('ohalt').textContent,o:$('ohvia').textContent})")
                t('usunięcie trasy: ramka i notatka o e-winiecie znikają',c=={'z':'','v':'','a':'','o':''},c)
            if nm.startswith('Racibórz') and not ws and ks:
                await pg.evaluate("()=>{const e=$('zginfo');e&&e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                box=await pg.evaluate("()=>{const r=$('zginfo').querySelector('summary').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
                await pg.mouse.click(box[0],box[1]);await pg.wait_for_timeout(300)
                o=await pg.evaluate("()=>$('zginfo').querySelector('details').open")
                await pg.screenshot(path=f'{OUT}/plan_lato_{VER.split()[-1]}.png')
                t('lato: dotknięcie nagłówka rozwija ramkę z limitami',o is True,o)
        # noc – kontrast napisów w ramce
        M['SC'].update(a=(50.09,18.22),b=(48.21,16.37),st=[('',False)])
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        ok=await plan(pg,(50.09,18.22),(48.21,16.37),f'{Y}-01-15T10:00','Cel nocą')
        await pg.wait_for_timeout(300)
        cs=await pg.evaluate("""()=>{const e=$('zginfo');if(!e)return null;const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m};
          const L=c=>{const [r,g,b]=P(c).slice(0,3).map(v=>{v/=255;return v<=0.03928?v/12.92:((v+0.055)/1.055)**2.4});return 0.2126*r+0.7152*g+0.0722*b};
          const fg=getComputedStyle(e.querySelector('.zgC span')).color,bg=getComputedStyle(e).backgroundColor;const a=L(fg),b=L(bg);return {fg,bg,cr:(Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)}}""")
        await pg.evaluate("()=>{const e=$('zginfo');e&&e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/plan_noc_{VER.split()[-1]}.png')
        t('noc: ramka widoczna, kontrast tekstu co najmniej 4,5',ok and cs is not None and cs['cr']>=4.5,cs)
        t('bez błędów w konsoli',not [l for l in logs if l.startswith('pageerror')],logs[-5:])
        await b.close()
    t.end()
asyncio.run(main())
