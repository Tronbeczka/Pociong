# Wersja 717: limity sezonowe z mapy – „100 @ winter” (Finlandia: autostrada 120 → zimą 100; od 1 XI do 31 III na pewno, znaki zmienne – od 1 XII; przełom pór
# roku – szary znak), dawny tag „maxspeed:seasonal:winter”, okres w roku („80 @ (Oct 15-Apr 15)” w Szwecji, „120 @ (Nov-Mar)” na niemieckiej autostradzie bez
# limitu); wyższy limit sezonowy (Łotwa „110 @ (May 1-Oct 1)” przy 90) – pomijany; „@ winter” w Norwegii – grudzień–luty na pewno, listopad i marzec – szary znak;
# z warunkiem czasowym – niższy z obu; kierunki (maxspeed:forward/backward); znak na ekranie: niepewny – szary, bez upomnienia głosem i bez zapowiedzi (limAt)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v717.html');VER=os.environ.get('VER','wersja 717')
OUT='/tmp/shots/v717';os.makedirs(OUT,exist_ok=True)
SETUP="""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];window.__SP=buildSP({elements:[
  {type:'way',id:1,tags:{highway:'motorway',ref:'VT3',maxspeed:'120','maxspeed:conditional':'100 @ winter'},geometry:g(61.20,24.30)},
  {type:'way',id:2,tags:{highway:'motorway',ref:'VT1',maxspeed:'120','maxspeed:conditional':'100 @ winter','maxspeed:variable:max':'120'},geometry:g(60.30,24.00)},
  {type:'way',id:3,tags:{highway:'trunk',ref:'27',maxspeed:'100','maxspeed:seasonal:winter':'80'},geometry:g(63.90,25.00)},
  {type:'way',id:4,tags:{highway:'trunk',ref:'A2',maxspeed:'90','maxspeed:conditional':'110 @ (May 1-Oct 1)'},geometry:g(57.10,24.60)},
  {type:'way',id:5,tags:{highway:'primary',ref:'56',maxspeed:'100','maxspeed:conditional':'80 @ (Oct 15-Apr 15)'},geometry:g(59.50,16.00)},
  {type:'way',id:6,tags:{highway:'motorway',ref:'VT4','maxspeed:conditional':'100 @ winter'},geometry:g(61.80,25.70)},
  {type:'way',id:7,tags:{highway:'primary',ref:'7',maxspeed:'80','maxspeed:conditional':'70 @ winter'},geometry:g(60.50,10.50)},
  {type:'way',id:8,tags:{highway:'motorway',ref:'VT7',maxspeed:'120','maxspeed:conditional':'100 @ (06:00-22:00); 80 @ winter'},geometry:g(60.50,26.50)},
  {type:'way',id:9,tags:{highway:'motorway',ref:'A9',maxspeed:'none','maxspeed:conditional':'120 @ (Nov-Mar)'},geometry:g(48.50,11.50)},
  {type:'way',id:10,tags:{highway:'motorway',ref:'A6',maxspeed:'130','maxspeed:conditional':'110 @ wet'},geometry:g(47.00,3.00)},
  {type:'way',id:11,tags:{highway:'primary',ref:'5','maxspeed:forward':'100','maxspeed:backward':'80','maxspeed:conditional':'90 @ winter'},geometry:g(62.50,27.00)}]},60,20);
  return window.__SP.map(e=>[e.v,e.vc?e.vc.map(r=>r.W?'W'+(r.VS?'z':''):r.S?'S':r.P?'P':'?').join(''):''])}"""
PICK="""(a)=>{const [la,lo,t,hd]=a;const o=Date.now;Date.now=()=>t;try{const D={lat:60,lon:20,SP:window.__SP},kx=111195*Math.cos(60*Math.PI/180);   // drogi z buildSP(…,60,20)
  for(const e of D.SP)if(e.vc)for(const r of e.vc)r._t=0;const v=spPick(D,(lo-20)*kx,(la-60)*111195+500,hd==null?0:hd,50);return [v===undefined?'brak':v,spUnc]}finally{Date.now=o}}"""
UI="""(a)=>{const [t0,kmh]=a;const o=Date.now;try{if(!vec||!vecData)return 'brak mapy wektorowej';
  Date.now=()=>t0;
  vecData=Object.assign(vecData,{lat:60.30,lon:24.00,SP:buildSP({elements:[{type:'way',id:2,tags:{highway:'motorway',ref:'VT1',maxspeed:'120','maxspeed:conditional':'100 @ winter','maxspeed:variable:max':'120'},geometry:[{lat:60.30,lon:24.00},{lat:60.31,lon:24.00}]}]},60.30,24.00)});
  lastH=0;overSince=0;lastOverSay=0;window.__say=[];const os=say;say=function(){window.__say.push(arguments[0]);return os.apply(this,arguments)};
  const P={lat:60.30+500/111195,lon:24.00,speed:kmh/3.6};
  try{updLimit(P);Date.now=()=>t0+8000;updLimit(P);Date.now=()=>t0+16000;updLimit(P)}finally{say=os}
  return {v:$('limv').textContent.trim(),on:$('lim').style.display,imp:$('lim').classList.contains('imp'),say:window.__say.slice(),ahead:limAt(60.30+500/111195,24.00,0)}}finally{Date.now=o}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate(SETUP)
        exp=[[120,'W'],[120,'Wz'],[100,'W'],[90,'S'],[100,'S'],[None,'W'],[80,'W'],[120,'PW'],[0,'S'],[130,''],[None,'W']]
        if r!=exp:
            t('dane limitów: warunki sezonowe zapamiętane („@ winter”, dawny tag, okresy w roku; znaki zmienne – osobno)',False,r);await b.close();t.end();return
        t('dane limitów: „@ winter”, „maxspeed:seasonal:winter”, okresy w roku („Oct 15-Apr 15”, „Nov-Mar”, także wyższy „May 1-Oct 1”), znaki zmienne; „110 @ wet” – pominięte',True,r)
        q=await pg.evaluate("()=>[spCond('100 @ winter'),spCond('80 @ (Nov-Mar)'),spCond('110 @ wet'),spCond('',{'maxspeed:seasonal:winter':'80'}),spCond('120 @ (2026 Nov-2027 Mar)'),spCond('90 @ (Jun 1-Aug 31); 80 @ (winter)')].map(x=>x&&x.map(r=>[r.v,r.W?'W':r.S?JSON.stringify(r.S):r.P?'P':'?']))")
        t('spCond: „100 @ winter”, „80 @ (Nov-Mar)” – 1 XI–31 III, „110 @ wet” – nic, dawny tag zimowy, z latami – nic, dwa warunki sezonowe',
          q==[[[100,'W']],[[80,'[[1101,331]]']],None,[[80,'W']],None,[[90,'[[601,831]]'],[80,'W']]],q)
        T0=await pg.evaluate("""()=>{const d=(y,m,dd,h)=>new Date(y,m,dd,h,0).getTime();return {JAN:d(2027,0,15,10),JUL:d(2027,6,15,10),NOV:d(2026,10,15,10),APR:d(2027,3,10,10),OCT:d(2026,9,20,10),
          MAR:d(2027,2,10,10),JUL23:d(2027,6,15,23),JAN23:d(2027,0,15,23)}}""")
        async def pk(la,lo,k,hd=0):return await pg.evaluate(PICK,[la,lo,T0[k],hd])
        q={k:await pk(61.20,24.30,k) for k in ('JAN','JUL','NOV','APR','OCT','MAR')}
        t('Finlandia, autostrada 120 z „100 @ winter”: styczeń, listopad, marzec – 100; lipiec – 120; 10 kwietnia i 20 października – 100 niepewne (szary znak)',
          q=={'JAN':[100,False],'JUL':[120,False],'NOV':[100,False],'APR':[100,True],'OCT':[100,True],'MAR':[100,False]},q)
        q={k:await pk(60.30,24.00,k) for k in ('JAN','JUL','NOV','APR')}
        t('ta sama ze znakami zmiennymi: styczeń – 100, lipiec – 120, listopad i kwiecień – 100 niepewne',q=={'JAN':[100,False],'JUL':[120,False],'NOV':[100,True],'APR':[100,True]},q)
        q=[await pk(63.90,25.00,'JAN'),await pk(63.90,25.00,'JUL')]
        t('dawny tag „maxspeed:seasonal:winter=80” przy 100: styczeń – 80, lipiec – 100',q==[[80,False],[100,False]],q)
        q=[await pk(57.10,24.60,'JUL'),await pk(57.10,24.60,'JAN')]
        t('Łotwa, 90 z „110 @ (May 1-Oct 1)” – wyższy limit sezonowy pomijany: lipiec i styczeń – 90',q==[[90,False],[90,False]],q)
        q={k:await pk(59.50,16.00,k) for k in ('JAN','JUL','APR','NOV')}
        t('Szwecja, 100 z „80 @ (Oct 15-Apr 15)”: styczeń, 10 kwietnia, listopad – 80; lipiec – 100',q=={'JAN':[80,False],'JUL':[100,False],'APR':[80,False],'NOV':[80,False]},q)
        q={k:await pk(61.80,25.70,k) for k in ('JAN','JUL','APR')}
        t('Finlandia, autostrada bez limitu w tagach z „100 @ winter”: styczeń – 100, lipiec – brak (null), kwiecień – 100 niepewne',q=={'JAN':[100,False],'JUL':[None,False],'APR':[100,True]},q)
        q={k:await pk(60.50,10.50,k) for k in ('JAN','NOV','MAR','JUL')}
        t('Norwegia, 80 z „70 @ winter”: styczeń – 70; listopad i marzec – 70 niepewne; lipiec – 80',q=={'JAN':[70,False],'NOV':[70,True],'MAR':[70,True],'JUL':[80,False]},q)
        q={k:await pk(60.50,26.50,k) for k in ('JAN','JUL','JUL23','JAN23')}
        t('120 z „100 @ (06:00-22:00); 80 @ winter”: styczeń 10:00 i 23:00 – 80, lipiec 10:00 – 100, lipiec 23:00 – 120',q=={'JAN':[80,False],'JUL':[100,False],'JUL23':[120,False],'JAN23':[80,False]},q)
        q=[await pk(48.50,11.50,'JAN'),await pk(48.50,11.50,'JUL'),await pk(47.00,3.00,'JAN')]
        t('Niemcy, autostrada bez limitu z „120 @ (Nov-Mar)”: styczeń – 120, lipiec – bez ograniczenia (0); „110 @ wet” – 130',q==[[120,False],[0,False],[130,False]],q)
        q=[await pk(62.50,27.00,'JAN',0),await pk(62.50,27.00,'JAN',180),await pk(62.50,27.00,'JUL',0),await pk(62.50,27.00,'JUL',180)]
        t('kierunki 100/80 z „90 @ winter”: zimą w kierunku drogi – 90, pod prąd – 80 (niższy zwykły); latem – 100 i 80',q==[[90,False],[80,False],[100,False],[80,False]],q)
        a=await pg.evaluate(UI,[T0['JAN'],130]);c=await pg.evaluate(UI,[T0['NOV'],130])
        t('znak na ekranie (autostrada ze znakami zmiennymi, 130 km/h): styczeń – 100, zwykły znak, upomnienie głosem, zapowiedź (limAt) 100; listopad – 100 szary, bez upomnienia i bez zapowiedzi',
          isinstance(a,dict) and isinstance(c,dict) and a['v']=='100' and a['on']=='flex' and not a['imp'] and 'over' in a['say'] and a['ahead']==100
          and c['v']=='100' and c['on']=='flex' and c['imp'] and 'over' not in c['say'] and c['ahead'] is None,(a,c))
        await pg.screenshot(path=f'{OUT}/znak_listopad_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
