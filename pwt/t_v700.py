# Wersja 700: fotoradary w Niemczech i Szwajcarii – camBanAt (Berlin, Monachium – DE; Zurych, Bazylea – CH; Wrocław, Praga, Wiedeń – nic); warstwa
# fotoradarów bez tych z Niemiec; okienko „Za … m fotoradar”: w Polsce jest, w Niemczech – nie, w Polsce z wyłączonym „Pokazuj fotoradary…” – nie;
# „czy są fotoradary?” w Berlinie – o zakazie; planer Szczecin → Berlin – w ramce zdanie o fotoradarach (Czechy – bez); przed granicą PL → DE –
# przypomnienie z limitami i zdaniem o fotoradarach
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v700.html');VER=os.environ.get('VER','wersja 700')
OUT='/tmp/shots/v700';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
CB='Fotoradary: korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.'
SIG="""(x)=>{signsNext=Date.now()+1e9;signs={list:[],haz:[{id:'h'+x[2],lat:x[0]+250/111195,lon:x[1],kind:'camera',avg:false,ms:null}]};lastH=0;
  $('sig').classList.remove('on');signCheck({lat:x[0],lon:x[1],speed:20,heading:0});return {on:$('sig').classList.contains('on'),t:$('sigt').textContent}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("()=>typeof camBanAt==='function'?[[52.52,13.40],[48.14,11.58],[47.377,8.54],[47.56,7.59],[51.10,17.03],[50.08,14.44],[48.21,16.37]].map(q=>camBanAt(q[0],q[1])):null")
        if r is None:
            t('camBanAt: Niemcy i Szwajcaria',False,r);await b.close();t.end();return
        t('kraje z zakazem: Berlin, Monachium – DE; Zurych, Bazylea – CH; Wrocław, Praga, Wiedeń – nic',r==['DE','DE','CH','CH','','',''],r)
        # warstwa fotoradarów
        r=await pg.evaluate("""()=>{camCells.set('t700',{ok:true,next:0,list:Object.assign([{id:70001,lat:52.52,lon:13.40,dir:null,ms:'',avg:false,role:''},{id:70002,lat:51.12,lon:17.03,dir:null,ms:'',avg:false,role:''},
          {id:70003,lat:47.377,lon:8.54,dir:null,ms:'',avg:true,role:'from'}],{rels:[]})});camRebuild();const ids=cams.map(c=>c.id).filter(i=>i>=70001&&i<=70003);camCells.delete('t700');camRebuild();return ids}""")
        t('warstwa fotoradarów: bez Berlina i Zurychu, z Wrocławiem',r==[70002],r)
        # okienko znaku
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        a=await pg.evaluate(SIG,[51.1079,17.0385,1])
        t('okienko znaku w Polsce: „Za 250 m fotoradar”',a['on'] and a['t'].replace('\u00a0',' ')=='Za 250 m fotoradar',a)
        c=await pg.evaluate(SIG,[52.52,13.40,2])
        t('okienko znaku w Niemczech (Berlin) – bez fotoradaru',not c['on'],c)
        await pg.evaluate("()=>{$('camShow').checked=false}")
        d=await pg.evaluate(SIG,[51.1079,17.0385,3])
        await pg.evaluate("()=>{$('camShow').checked=true}")
        t('w Polsce z wyłączonym „Pokazuj fotoradary na mapie i ostrzegaj” – bez okienka fotoradaru',not d['on'],d)
        # głos w Berlinie
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,52.52,13.40,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,52.52,13.40,0,0);await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('czy są fotoradary')}");await pg.wait_for_timeout(400)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„czy są fotoradary?” w Berlinie: „W Niemczech korzystanie z ostrzeżeń o fotoradarach jest zakazane – aplikacja ich tu nie pokazuje.”',sp==['W Niemczech korzystanie z ostrzeżeń o fotoradarach jest zakazane – aplikacja ich tu nie pokazuje.'],sp)
        # planer
        for nm,a0,b0,exp in (('Szczecin → Berlin',(53.43,14.55),(52.52,13.40),True),('Racibórz → Wiedeń',(50.09,18.22),(48.21,16.37),False)):
            M['SC'].update(a=a0,b=b0,st=[('',False)])
            await goto(pg,a0[0],a0[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value='';showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(b0))
            ok=False
            for _ in range(80):
                if await pg.evaluate("()=>!!planRoute.r&&!!$('zginfo').textContent"):ok=True;break
                await pg.wait_for_timeout(250)
            C=await pg.evaluate("()=>[...$('zginfo').querySelectorAll('.zgC')].map(c=>[...c.children].map(x=>x.textContent))")
            hasCB=[c[0] for c in C if CB in c]
            t(f'planer {nm}: '+('w ramce przy Niemczech „'+CB+'”' if exp else 'bez zdania o fotoradarach (Czechy, Austria)'),ok and (hasCB==['Niemcy'] if exp else hasCB==[]),(ok,C))
            if exp:
                await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/planer_de_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # przed granicą PL → DE
        A=(51.16,15.10);B=(51.16,14.88)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?Math.round(g.al):null}")
        if bd:
            for dd in range(0,bd-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],270,30);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Niemcy'))")
        exp='Limity prędkości: 50 w zabudowie, 100 poza, na autostradach zwykle bez limitu (zalecane 130). Fotoradarów aplikacja tu nie pokazuje – w Niemczech korzystanie z ostrzeżeń o nich jest zakazane.'
        if (int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0)>=705:exp='Limity: 50 w zabudowie, 100 poza, autostrady zwykle bez limitu. Fotoradary: bez ostrzeżeń (zakaz).'   # od 705 krótszy tekst
        t('przed granicą z Niemcami: przypomnienie z limitami i zdaniem o fotoradarach',ok and bd is not None and len(L)==1 and L[0]['t2']==exp,(ok,bd,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
