# Wersja 609: strefy czystego transportu – dane z przejazdy/sct.json (kopia na urządzeniu bez sieci), wiersz na karcie trasy w planerze,
# notatka z linkiem do zasad miasta, strefa zapowiedziana („od …”), strefa zniesiona pominięta, przełącznik w ustawieniach
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v609.html');VER=os.environ.get('VER','wersja 609')
OUT='/tmp/shots/v609';os.makedirs(OUT,exist_ok=True)
C=(51.081269,17.008625)   # punkt ok. 4 km od startu trasy testowej (do 51.03, 16.77)
def zone(c,dy=.0045,dx=.0072,**tags):
    la,lo=c;r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
CARD="""()=>{const c=[...document.querySelectorAll('#altlist .alt')];return {n:c.length,rows:c.map(x=>{const e=x.querySelector('.rcz');return e?e.textContent:null}),
  ic:c.map(x=>!!x.querySelector('.rcz svg')),note:$('sctinfo').textContent,href:[...$('sctinfo').querySelectorAll('a')].map(a=>a.href+'|'+a.target+'|'+a.rel+'|'+a.textContent),
  vis:getComputedStyle($('sctinfo')).display!=='none'}}"""
async def start(p,z=None,ls=None):
    L={'wxMap':'false'};L.update(ls or {})
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls=L)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    if z is not None:await pg.evaluate(INJ,z)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)&&document.querySelectorAll('#altlist .alt').length>0"):break
        await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(600)
    return b,pg,logs
async def main():
    t=T()
    async with async_playwright() as p:
        # 1) prawdziwe dane (kopia pliku z akcji GitHub)
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        # (w testach adres raw.githubusercontent.com z nazwą właściciela jak w repozytorium – tak podaje go h.py; strona z github.io ma nazwę małymi literami)
        # (714: gdy start strony trwał ponad 6 s, aplikacja zaczynała już własne pobieranie – z adresem małymi literami, którego h.py nie podaje – i test dołączał do niego; teraz test czeka na nie i pobiera od nowa)
        r=await pg.evaluate("async()=>{if(typeof sctLoad!=='function')return null;window.__xsRaw='https://raw.githubusercontent.com/Tronbeczka/Pociong/main/przejazdy/';try{if(sctP)await sctP}catch(e){}SCT=null;sctNext=0;sctP=null;await sctLoad();return SCT&&SCT.z.map(z=>[sctNm(z),z.web,z.sd,z.o.length])}")
        t('dane o strefach: Warszawa, Kraków, Szczecin, Katowice – ze stronami z zasadami i datami',bool(r) and [x[0] for x in r]==['Warszawa','Kraków','Szczecin','Katowice'] and all(x[1].startswith('https://') and x[2] for x in r),r)
        if not r:
            await b.close();t.end();return
        q=await pg.evaluate("""()=>({pk:sctIn(SCT.z[0],52.2318,21.0060),wil:sctIn(SCT.z[0],52.165,21.09),kr:sctIn(SCT.z[1],50.0617,19.9373),wl:SCT.z.some(z=>sctIn(z,51.1099,17.0326)),
          line:(sctLine([[52.23,20.80],[52.23,21.20]])||[]).map(x=>[sctNm(x.z),Math.round(x.al/100)*100])})""")
        t('w strefie: Pałac Kultury, Rynek w Krakowie; poza: Wilanów, Wrocław',q['pk'] and not q['wil'] and q['kr'] and not q['wl'],q)
        t('trasa przez Warszawę (zachód–wschód): wjazd do strefy po ok. 10,7 km',len(q['line'])==1 and q['line'][0][0]=='Warszawa' and 10500<=q['line'][0][1]<=10900,q['line'])
        # bez sieci: kopia z urządzenia
        q=await pg.evaluate("async()=>{window.__xsBase='https://127.0.0.1:9/';window.__xsRaw='https://127.0.0.1:9/';SCT=null;sctNext=0;await sctLoad();return {n:SCT?SCT.z.length:0,next:Math.round((sctNext-Date.now())/60000)}}")
        t('bez sieci: strefy z kopii na urządzeniu, ponowna próba za godzinę',q['n']==4 and 58<=q['next']<=60,q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # 2) trasa przez strefę (strefa testowa ok. 4 km od startu)
        b,pg,logs=await start(p,[zone(C)])
        r=await pg.evaluate(CARD)
        t('karta trasy: „Strefa czystego transportu: Wrocław” z ikoną liścia',r['n']>=1 and r['rows'][0]=='Strefa czystego transportu: Wrocław' and r['ic'][0],r)
        t('pod kartami: wymagania i link „Wrocław” do zasad (nowa karta)',r['vis'] and r['note']=='Do strefy czystego transportu wjadą tylko auta spełniające jej wymagania (normy emisji spalin) – sprawdź, czy Twoje auto może wjechać. Zasady: Wrocław.'
          and r['href']==['https://example.org/sct|_blank|noopener|Wrocław'],r)
        q=await pg.evaluate("()=>route&&route.sct?route.sct.map(x=>[sctNm(x.z),Math.round(x.al)]):null")
        t('trasa prowadzenia: wjazd do strefy po ok. 3,5 km',bool(q) and len(q)==1 and 3200<=q[0][1]<=3800,q)
        await pg.screenshot(path=f'{OUT}/t_card_{VER.split()[-1]}.png')
        # przełącznik w ustawieniach
        q=await pg.evaluate("()=>{const e=$('sctOn');if(!e)return null;const g=e.closest('[data-g]')||e.closest('section');return {chk:e.checked,lab:e.closest('label').textContent.trim(),g:g?g.getAttribute('data-g'):null}}")
        t('ustawienia (Jazda i bateria): „Strefy czystego transportu na trasie” – włączone',bool(q) and q['chk'] and q['lab']=='Strefy czystego transportu na trasie' and q['g']=='drive',q)
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=false;e.dispatchEvent(new Event('change'))}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(CARD);q=await pg.evaluate("()=>({ls:localStorage.getItem('sctOn'),sct:route&&route.sct})")
        t('wyłączone: bez wiersza i notatki, trasa bez stref, zapisane',r['rows'][0] is None and not r['vis'] and q['ls']=='false' and q['sct'] is None,(r,q))
        await pg.evaluate("()=>{const e=$('sctOn');e.checked=true;e.dispatchEvent(new Event('change'))}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(CARD)
        t('włączone ponownie: wiersz wraca',r['rows'][0]=='Strefa czystego transportu: Wrocław',r)
        await pg.evaluate("()=>{clearRoute()}");await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({tx:$('sctinfo').textContent,vis:getComputedStyle($('sctinfo')).display!=='none'})")
        t('po usunięciu trasy – bez notatki o strefie (także w planerze bez trasy)',q['tx']=='' and not q['vis'],q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # 3) strefa zapowiedziana i strefa zniesiona
        b,pg,logs=await start(p,[zone(C,start_date='2099-03-01'),dict(zone((51.03,16.77)),id='rOLD',tags={'name':'Stara','end_date':'2020-01-01'})])
        r=await pg.evaluate(CARD)
        t('strefa zapowiedziana: „… Wrocław (od 1 marca 2099)”; zniesiona – pominięta',r['rows'][0]=='Strefa czystego transportu: Wrocław (od 1 marca 2099)' and await pg.evaluate("()=>SCT.z.length")==1,r)
        # 4) ulica graniczna: trasa wzdłuż boku strefy 30 m w środku – bez wjazdu; 60 m w środku – wjazd
        q=await pg.evaluate("""()=>{const la=51.081269,lo=17.008625,dy=.0045,dx=.0072,m=1/(111195*Math.cos(la*Math.PI/180));
          const L=k=>sctLine([[la-dy*.9,lo-dx+k*m],[la+dy*.9,lo-dx+k*m]]);return {a30:L(30),a60:(L(60)||[]).map(x=>Math.round(x.al))}}""")
        t('trasa wzdłuż granicy strefy (30 m w środku) – bez wjazdu; 60 m w środku – wjazd od razu',q['a30'] is None and q['a60']==[0],q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
