# Wersja 707: maxspeed:conditional – limity zależne od pory dnia: holenderska autostrada 130 z „100 @ (06:00-19:00)” (w poniedziałek o 10:00 – 100, o 21:00 – 130);
# polska ulica 50 z „30 @ (Mo-Fr 07:00-17:00)” (poniedziałek 8:00 – 30, 18:00 – 50, sobota 8:00 – 50); niemiecka autostrada bez limitu z „120 @ (22:00-06:00)”
# (23:00 – 120, 12:00 – bez ograniczenia); „110 @ wet” – pomijane (130); znak na ekranie (updLimit) – 100 w dzień na autostradzie w Holandii
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v707.html');VER=os.environ.get('VER','wersja 707')
OUT='/tmp/shots/v707';os.makedirs(OUT,exist_ok=True)
SETUP="""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];window.__SP=buildSP({elements:[
  {type:'way',id:1,tags:{highway:'motorway',ref:'A2',maxspeed:'130','maxspeed:conditional':'100 @ (06:00-19:00)'},geometry:g(52.00,5.00)},
  {type:'way',id:2,tags:{highway:'residential',name:'Szkolna',maxspeed:'50','maxspeed:conditional':'30 @ (Mo-Fr 07:00-17:00)'},geometry:g(51.10,17.00)},
  {type:'way',id:3,tags:{highway:'motorway',ref:'A9',maxspeed:'none','maxspeed:conditional':'120 @ (22:00-06:00)'},geometry:g(48.30,11.60)},
  {type:'way',id:4,tags:{highway:'motorway',ref:'A1',maxspeed:'130','maxspeed:conditional':'110 @ wet'},geometry:g(47.00,8.00)}]},50,15);
  return window.__SP.map(e=>[e.v,e.vc?e.vc.length:0])}"""
PICK="""(a)=>{const [la,lo,t]=a;const o=Date.now;Date.now=()=>t;try{const D={lat:50,lon:15,SP:window.__SP},kx=111195*Math.cos(50*Math.PI/180);   // drogi z buildSP(…,50,15) – układ względem (50, 15)
  for(const e of D.SP)if(e.vc)for(const r of e.vc)r._t=0;return spPick(D,(lo-15)*kx,(la-50)*111195+500,0,50)}finally{Date.now=o}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate(SETUP)
        if r!=[[130,1],[50,1],[0,1],[130,None]] and r!=[[130,1],[50,1],[0,1],[130,0]]:
            t('maxspeed:conditional w danych limitów (buildSP)',False,r);await b.close();t.end();return
        t('dane limitów: warunki czasowe zapamiętane (trzy drogi), „110 @ wet” – pominięte',True,r)
        T0=await pg.evaluate("()=>[new Date(2027,0,4,10,0).getTime(),new Date(2027,0,4,21,0).getTime(),new Date(2027,0,4,8,0).getTime(),new Date(2027,0,4,18,0).getTime(),new Date(2027,0,9,8,0).getTime(),new Date(2027,0,4,23,0).getTime(),new Date(2027,0,4,12,0).getTime()]")
        mon10,mon21,mon8,mon18,sat8,mon23,mon12=T0
        q=[await pg.evaluate(PICK,[52.00,5.00,mon10]),await pg.evaluate(PICK,[52.00,5.00,mon21])]
        t('Holandia, autostrada 130 z „100 @ (06:00-19:00)”: poniedziałek 10:00 – 100, 21:00 – 130',q==[100,130],q)
        q=[await pg.evaluate(PICK,[51.10,17.00,mon8]),await pg.evaluate(PICK,[51.10,17.00,mon18]),await pg.evaluate(PICK,[51.10,17.00,sat8])]
        t('ulica 50 z „30 @ (Mo-Fr 07:00-17:00)”: poniedziałek 8:00 – 30, 18:00 – 50, sobota 8:00 – 50',q==[30,50,50],q)
        q=[await pg.evaluate(PICK,[48.30,11.60,mon23]),await pg.evaluate(PICK,[48.30,11.60,mon12])]
        t('Niemcy, autostrada bez limitu z „120 @ (22:00-06:00)”: 23:00 – 120, 12:00 – bez ograniczenia (0)',q==[120,0],q)
        q=await pg.evaluate(PICK,[47.00,8.00,mon10])
        t('„110 @ wet” – bez znaczenia (130)',q==130,q)
        # znak na ekranie: Holandia w dzień
        s=await pg.evaluate("""(t0)=>{const o=Date.now;Date.now=()=>t0;try{if(!vec||!vecData)return 'brak mapy wektorowej';
          vecData=Object.assign(vecData,{lat:52.00,lon:5.00,SP:buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'A2',maxspeed:'130','maxspeed:conditional':'100 @ (06:00-19:00)'},geometry:[{lat:52.00,lon:5.00},{lat:52.01,lon:5.00}]}]},52.00,5.00)});
          lastH=0;updLimit({lat:52.00+500/111195,lon:5.00,speed:25});return {v:$('limv').textContent.trim(),on:$('lim').style.display}}finally{Date.now=o}}""",mon10)
        t('znak ograniczenia na ekranie (Holandia, poniedziałek 10:00): 100',isinstance(s,dict) and s['v']=='100' and s['on']=='flex',s)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
