# Wersja 282: bateria – informacja o automatycznym trybie oszczędnym, „Podłącz ładowarkę” przy ≤10% w czasie jazdy (raz na rozładowanie),
# ręczny tryb oszczędny działa po ponownym uruchomieniu także bez Battery API (Safari, Firefox)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v282.html');VER=os.environ.get('VER','wersja 282')
MOCK="""(()=>{try{if(localStorage.getItem('__nobat')==='1'){Object.defineProperty(navigator,'getBattery',{value:undefined,configurable:true});return}
  const B=new EventTarget();B.level=.5;B.charging=false;B.chargingTime=Infinity;B.dischargingTime=7200;window.__bat=B;
  Object.defineProperty(navigator,'getBattery',{value:()=>Promise.resolve(B),configurable:true})}catch(e){}})()"""
SET="(a)=>{const B=window.__bat;if(a.lv!=null)B.level=a.lv;if(a.ch!=null){B.charging=a.ch;B.dispatchEvent(new Event('chargingchange'))}B.dispatchEvent(new Event('levelchange'))}"
TOAST="()=>{const e=$('evToast');return e.style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,k:e.dataset.k,ic:!!$('evIc').querySelector('svg')}:null}"
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def toast(pg,sec):
    for _ in range(sec*4):
        q=await pg.evaluate(TOAST)
        if q:return q
        await pg.wait_for_timeout(250)
    return None
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.context.add_init_script(MOCK)
        await pg.goto(ORIGIN,wait_until='load');await ready(pg);await fix(pg,51.1079,17.0385,0,0)
        await pg.wait_for_timeout(800)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;window.__said=[];speak=function(x,...a){window.__said.push(x);return o.apply(this,[x,...a])}}")
        r=await pg.evaluate("()=>({eco:!!ecoOn,cls:document.body.classList.contains('eco')})")
        t('bateria 50%: bez trybu oszczędnego',not r['eco'] and not r['cls'],r)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate(SET,{'lv':.19});q=await toast(pg,4)
        r=await pg.evaluate("()=>({eco:!!ecoOn,cls:document.body.classList.contains('eco'),man:$('eco').checked})")
        t('bateria 19%: tryb oszczędny włączony automatycznie (przełącznik ręczny bez zmian)',r['eco'] and r['cls'] and not r['man'],r)
        t('… i informacja „🪫 Bateria 19% – tryb oszczędny” z wyjaśnieniem (ikona baterii, kolor ostrzeżenia)',q and q['t1']=='Bateria 19% – tryb oszczędny' and 'podłączeniu ładowarki' in q['t2'] and q['k']=='warn' and q['ic'],q)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate(SET,{'lv':.18});q=await toast(pg,2)
        t('kolejny spadek (18%): bez powtórki',q is None,q)
        t('bez trasy i bez ruchu: przy 19% nic nie mówi',not await pg.evaluate("()=>window.__said.some(x=>/Bateria/.test(x))"))
        # trasa – jazda
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none';$('evToast').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600)
        await pg.evaluate(SET,{'lv':.10});q=await toast(pg,6)
        said=await pg.evaluate("()=>window.__said.filter(x=>/Bateria|ładowark/.test(x))")
        t('w czasie jazdy przy 10%: „Bateria jest prawie rozładowana. Proszę podłączyć ładowarkę.”',said==['Bateria jest prawie rozładowana. Proszę podłączyć ładowarkę.'],said)
        t('… i na ekranie „Bateria 10% – podłącz ładowarkę”',q and q['t1']=='Bateria 10% – podłącz ładowarkę' and q['k']=='warn',q)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate(SET,{'lv':.09});await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{spoken={}}")   # bez 20-sekundowej blokady powtórek – powtórkę ma zatrzymać sam komunikat baterii
        await pg.evaluate(SET,{'lv':.08});q=await toast(pg,2)
        said=await pg.evaluate("()=>window.__said.filter(x=>/Bateria|ładowark/.test(x))")
        t('dalszy spadek (9%, 8%): raz na rozładowanie',len(said)==1 and q is None,(said,q))
        # ładowanie: tryb automatyczny wyłączony, komunikaty od nowa przy następnym rozładowaniu
        await pg.evaluate(SET,{'ch':True});await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({eco:!!ecoOn,cls:document.body.classList.contains('eco')})")
        t('ładowanie: tryb oszczędny wyłączony',not r['eco'] and not r['cls'],r)
        await pg.evaluate("()=>{spoken={}}")
        await pg.evaluate(SET,{'ch':False,'lv':.07});q=await toast(pg,6)
        said=await pg.evaluate("()=>window.__said.filter(x=>/Bateria|ładowark/.test(x))")
        t('po odłączeniu ładowarki przy 7%: znowu informacja i ostrzeżenie',len(said)==2,(said,q))
        # bez jazdy – bez ostrzeżenia
        await pg.evaluate("()=>{clearRoute();$('evToast').style.display='none'}");await fix(pg,51.1079,17.0385,30,0)
        await pg.evaluate(SET,{'ch':True});await pg.evaluate("()=>{spoken={}}")
        await pg.evaluate(SET,{'ch':False,'lv':.06});await pg.wait_for_timeout(800)
        said=await pg.evaluate("()=>window.__said.filter(x=>/Bateria|ładowark/.test(x))")
        t('bez trasy i postój: bez „Podłącz ładowarkę”',len(said)==2,said)
        # Safari / Firefox (bez Battery API): ręczny tryb oszczędny po ponownym uruchomieniu
        await pg.evaluate("()=>{localStorage.setItem('__nobat','1');LSput('eco',true)}")
        await pg.goto(ORIGIN,wait_until='load');await ready(pg);await pg.wait_for_timeout(800)
        r=await pg.evaluate("()=>({api:!!navigator.getBattery,eco:ecoOn===true,cls:document.body.classList.contains('eco'),man:$('eco').checked})")
        t('bez Battery API: ręczny tryb oszczędny działa po ponownym uruchomieniu',not r['api'] and r['eco'] and r['cls'] and r['man'],r)
        await pg.evaluate("()=>{$('eco').checked=false;$('eco').onchange()}")
        r=await pg.evaluate("()=>({eco:!!ecoOn,cls:document.body.classList.contains('eco')})")
        t('… i wyłączenie przełącznikiem',not r['eco'] and not r['cls'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
