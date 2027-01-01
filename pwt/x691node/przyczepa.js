// Wersja 728: jazda z przyczepą – limity zestawu (trlCap, trlCls), krótkie opisy (trlTx), przypomnienie przed granicą (bdTx) z przyczepą i bez, dane TRL_C, kraj (trlCC)
global.$=id=>(global.__el||{})[id]||null;
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/przyczepa_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('function parseMax(')+'\n'+
  grab('const CTRY_LIM=')+'\n'+grab('const CTRY_LIM_T=')+'\n'+grab('const ALC_C=')+'\n'+grab('const WT_C=')+'\n'+grab('const VIG_RB=')+'\n'+grab('function wtIn(')+'\n'+grab('function bdTx(')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+
  (L.some(l=>l.startsWith('const GC_C='))?'\n'+grab('const GC_C='):'\nconst GC_C={};')+(L.some(l=>l.startsWith('const INS_C='))?'\n'+grab('const INS_C=')+'\n'+grab('const WARN_C='):'\nconst INS_C={},WARN_C={};')+(L.some(l=>l.startsWith('const TRL_C='))?'\n'+grab('const TRL_C=')+'\n'+['trlOn','trlHv','trlCC','trlCls','trlCap','trlTx'].map(n=>grab('function '+n+'(')).join('\n')+(L.some(l=>l.startsWith('function trlDur('))?'\n'+grab('function trlDur(')+'\n'+grab('function trlDurAll('):''):'\nconst TRL_C={};function trlOn(){return false}')+'\nmodule.exports={trlDur:typeof trlDur!=="undefined"?trlDur:null,trlDurAll:typeof trlDurAll!=="undefined"?trlDurAll:null,trlCap:typeof trlCap!=="undefined"?trlCap:null,trlCls:typeof trlCls!=="undefined"?trlCls:null,trlTx:typeof trlTx!=="undefined"?trlTx:null,trlCC:typeof trlCC!=="undefined"?trlCC:null,GC_C,INS_C,WARN_C,TRL_C,ctryAt,ctrySure,ctryBd,ctryList,ctryVia,limMw,limDefCtry,parseMax,CTRY_LIM,CTRY_LIM_T,CTRY_NM,CTRY_GEN,ALC_C,WT_C,CAM_BAN,camBanAt,wtIn,bdTx,tzTx};');
const C=require('/tmp/nodect/przyczepa_m.js');let bad=0;const ok=(c,m)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+m)};
if(!C.trlCap){console.log('BŁĄD brak trlCap');console.log('BŁĘDÓW: 1');process.exit(0)}
const ON=(hv)=>{global.__el={trlOn:{checked:true},trlHv:{checked:!!hv}}},OFF=()=>{global.__el={}};
ON(false);
const W=(o)=>Object.assign({mo:0,mw:0,ow:0,jn:0,ln:null},o);
const cases=[['PL autostrada',W({mo:1,mw:1,ow:1,ln:2}),'PL',80],['PL ekspresowa',W({mw:1,ow:1,ln:2}),'PL',80],['PL ekspresowa jednojezdniowa',W({mw:1}),'PL',80],
 ['PL dwujezdniowa 2 pasy',W({ow:1,ln:2}),'PL',80],['PL dwujezdniowa bez liczby pasów',W({ow:1}),'PL',70],['PL jednokierunkowa 1 pas',W({ow:1,ln:1}),'PL',70],
 ['PL rondo 2 pasy',W({ow:1,jn:1,ln:2}),'PL',70],['PL zwykła',W({}),'PL',70],['PL dwukierunkowa 4 pasy (bez rozdzielenia)',W({ln:2}),'PL',70],
 ['DE autostrada',W({mo:1,mw:1,ow:1}),'DE',80],['DE krajowa',W({}),'DE',80],['CZ autostrada',W({mo:1,mw:1,ow:1}),'CZ',80],['SK autostrada',W({mo:1,mw:1,ow:1}),'SK',90],['SK zwykła',W({}),'SK',90],
 ['AT autostrada',W({mo:1,mw:1,ow:1}),'AT',100],['AT ekspresowa',W({mw:1,ow:1}),'AT',100],['AT zwykła',W({}),'AT',80],['AT dwujezdniowa 2 pasy (nie w Polsce – zwykła)',W({ow:1,ln:2}),'AT',80],
 ['HU autostrada',W({mo:1,mw:1,ow:1}),'HU',80],['HU ekspresowa',W({mw:1,ow:1}),'HU',70],['HU zwykła',W({}),'HU',70],
 ['SI autostrada',W({mo:1,mw:1,ow:1}),'SI',100],['SI zwykła',W({}),'SI',90],['HR autostrada',W({mo:1,mw:1,ow:1}),'HR',90],['HR ekspresowa',W({mw:1,ow:1}),'HR',80],['HR zwykła',W({}),'HR',80],
 ['IT autostrada',W({mo:1,mw:1,ow:1}),'IT',80],['IT ekspresowa',W({mw:1,ow:1}),'IT',70],['IT zwykła',W({}),'IT',70],['FR (bez danych)',W({mo:1,mw:1,ow:1}),'FR',null],['nieznany',W({}),null,null]];
for(const [n,w,cc,exp] of cases){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'zestaw do 3,5 t – '+n.padEnd(44)+' '+v)}
ON(true);
for(const [n,w,cc,exp] of [['AT autostrada',W({mo:1,mw:1,ow:1}),'AT',80],['AT zwykła',W({}),'AT',70],['SI autostrada',W({mo:1,mw:1,ow:1}),'SI',80],['SI zwykła',W({}),'SI',80],['SK autostrada',W({mo:1,mw:1,ow:1}),'SK',80],
  ['PL autostrada (bez zmian)',W({mo:1,mw:1,ow:1}),'PL',80],['HR autostrada (bez zmian)',W({mo:1,mw:1,ow:1}),'HR',90],['DE autostrada (bez zmian)',W({mo:1,mw:1,ow:1}),'DE',80]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'zestaw cięższy – '+n.padEnd(30)+' '+v)}
ON(false);
const T={DE:'80 poza zabudową i na autostradach',CZ:'80 poza zabudową i na autostradach',SK:'90 poza zabudową i na autostradach',AT:'80 poza zabudową, 100 na autostradach',HU:'70 poza zabudową, 80 na autostradach',
  SI:'90 poza zabudową, 100 na autostradach',HR:'80 poza zabudową, 90 na autostradach',IT:'70 poza zabudową, 80 na autostradach',PL:'70 poza zabudową, 80 na autostradach'};
for(const k in T)ok(C.trlTx(k)===T[k],'krótko '+k+': '+JSON.stringify(C.trlTx(k)));
ON(true);ok(C.trlTx('AT')==='70 poza zabudową, 80 na autostradach'&&C.trlTx('SI')==='80 poza zabudową i na autostradach'&&C.trlTx('SK')==='80 poza zabudową i na autostradach','krótko – zestaw cięższy: AT, SI, SK');
ON(false);
ok(C.bdTx('DE')==='Limity z przyczepą: 80 poza zabudową i na autostradach. Fotoradary: bez ostrzeżeń (zakaz).','przypomnienie DE z przyczepą: '+JSON.stringify(C.bdTx('DE')));
ok(C.bdTx('HR')==='Limity z przyczepą: 80 poza zabudową, 90 na autostradach.','przypomnienie HR z przyczepą: '+JSON.stringify(C.bdTx('HR')));
ok(C.bdTx('PL')==='Limity z przyczepą: 70 poza zabudową, 80 na autostradach.','przypomnienie PL z przyczepą: '+JSON.stringify(C.bdTx('PL')));
ok(C.bdTx('FR')==='Limity: '+C.CTRY_LIM_T.FR+'. Fotoradary: bez ostrzeżeń (zakaz).','przypomnienie FR z przyczepą (bez danych – jak bez przyczepy): '+JSON.stringify(C.bdTx('FR')));
ok(C.bdTx('MK')===(C.TRL_C.MK?'Limity z przyczepą: 80 poza zabudową i na autostradach. Potrzebna Zielona Karta.':'Limity: 50 w zabudowie, 80–90 poza, 130 na autostradach. Potrzebna Zielona Karta.'),'przypomnienie MK z przyczepą (od 733 z danymi): '+JSON.stringify(C.bdTx('MK')));
OFF();
ok(C.bdTx('DE')==='Limity: 50 w zabudowie, 100 poza, autostrady zwykle bez limitu. Fotoradary: bez ostrzeżeń (zakaz).','bez przyczepy – DE bez zmian: '+JSON.stringify(C.bdTx('DE')));
ok(C.bdTx('HR')==='Limity: '+C.CTRY_LIM_T.HR+'.','bez przyczepy – HR bez zmian');
for(const k in C.TRL_C){const t=C.TRL_C[k],g=A=>Array.isArray(A)&&A.length===3&&A.every(x=>x>=60&&x<=130);ok((t.a===null?g(t.b):g(t.a)&&(!t.b||(g(t.b)&&t.b.every((x,i)=>x<=t.a[i]))))&&typeof t.t==='string'&&t.t.length>20&&!/\.$/.test(t.t),'dane '+k+': '+JSON.stringify(t.a)+(t.b?' / cięższy '+JSON.stringify(t.b):''))}   // a: null – jak samochód (730: Francja)
for(const k in C.TRL_C)ok(!!C.CTRY_LIM[k],'kraj '+k+' obsługiwany (CTRY_LIM)');
ON(false);
for(const [n,la,lo,exp] of [['Wrocław',51.11,17.03,'PL'],['Drezno',51.05,13.74,'DE'],['Wiedeń',48.21,16.37,'AT'],['Zagrzeb',45.81,15.98,'HR'],['Londyn',51.51,-0.13,null]]){const v=C.trlCC(la,lo);ok(v===exp,'kraj dla limitu zestawu: '+n+' '+v)}
if(C.trlDur){   // Wersja 729: czas przejazdu z przyczepą
  const mk=(Q,steps,extra)=>{const co=[];for(let i=1;i<Q.length;i++)for(let k=0;k<40;k++){const t=k/40;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);
    let L=0;for(let i=1;i<co.length;i++)L+=dist(co[i-1][1],co[i-1][0],co[i][1],co[i][0]);const S=steps(L);return Object.assign({geometry:{coordinates:co},distance:L,duration:S.reduce((a,q)=>a+(q.dur||0),0),steps:S},extra||{})};
  const PLQ=[[51.10,17.03],[50.67,17.93]];
  ON(false);let r=mk(PLQ,L=>[{type:'depart',dist:2000,dur:180},{type:'continue',dist:L-2000,dur:(L-2000)/33.333},{type:'arrive',dist:0,dur:0}]);const d0=r.duration,L1=r.distance;C.trlDur(r);
  ok(Math.abs(r.d0-d0)<1e-6&&Math.abs(r.steps[0].dur-180)<1e-6&&Math.abs(r.steps[1].dur-(L1-2000)/(80/3.6))<1e-6&&Math.abs(r.duration-(180+(L1-2000)/(80/3.6)))<1e-6,'Polska: krok 120 km/h → 80 km/h, 40 km/h bez zmian; '+Math.round(d0)+' s → '+Math.round(r.duration)+' s');
  const dd=r.duration;C.trlDur(r);ok(r.duration===dd,'drugi raz – bez podwójnej poprawki');
  r=mk(PLQ,L=>[{type:'depart',dist:L,dur:L/16.7}]);const e0=r.duration;C.trlDur(r);ok(Math.abs(r.duration-e0)<1e-6&&r.d0===e0,'Polska: 60 km/h – bez zmian');
  r=mk(PLQ,L=>[{type:'depart',dist:5000,dur:300},{type:'ferry',fe:1,dist:L-5000,dur:60},{type:'arrive',dist:0,dur:0}]);C.trlDur(r);ok(Math.abs(r.duration-360)<1e-6,'krok promowy – bez zmian (nawet przy dużej „prędkości”)');
  r=mk([[48.80,2.20],[48.50,3.00]],L=>[{type:'depart',dist:L,dur:L/36}]);const f0=r.duration;C.trlDur(r);ok(Math.abs(r.duration-f0)<1e-6,'Francja (bez danych) – bez zmian');
  r=mk([[48.20,16.00],[47.90,14.50]],L=>[{type:'depart',dist:L,dur:L/36.1}]);const a0=r.duration,La=r.distance;C.trlDur(r);ok(Math.abs(r.duration-La/(100/3.6))<1e-6,'Austria: 130 → 100 km/h ('+Math.round(a0)+' → '+Math.round(r.duration)+' s)');
  ON(true);r=mk([[48.20,16.00],[47.90,14.50]],L=>[{type:'depart',dist:L,dur:L/36.1}]);C.trlDur(r);ok(Math.abs(r.duration-La/(80/3.6))<1e-3,'Austria, zestaw cięższy: 130 → 80 km/h');ON(false);
  r=mk(PLQ,L=>[{type:'depart',dist:L,dur:null}]);C.trlDur(r);ok(r.steps[0].dur===null,'krok bez czasu (TomTom) – bez zmian');
  const A=mk([[51.10,17.03],[50.95,17.80],[50.67,17.93]],L=>[{type:'depart',dist:L,dur:L/33.333}],{nm:'A'}),B=mk(PLQ,L=>[{type:'depart',dist:L,dur:L/21}],{nm:'B'});   // A – dłuższa autostradą 120 km/h, B – krótsza, 75,6 km/h
  const car=[A,B].sort((u,v)=>u.duration-v.duration);car[0].alts=car;ok(car[0].nm==='A','bez przyczepy najszybsza A (dłuższa, autostrada 120 km/h): A '+Math.round(A.duration)+' s, B '+Math.round(B.duration)+' s');
  OFF();let x=C.trlDurAll(car[0]);ok(x===A&&x.d0==null&&A.alts.length===2,'przyczepa wyłączona – trasy bez zmian');
  ON(false);x=C.trlDurAll(A);ok(x.nm==='B'&&x.alts&&x.alts.map(q=>q.nm).join()==='B,A'&&A.alts===undefined&&A.d0!=null&&B.d0!=null,'z przyczepą najszybsza B (kolejność B, A; alts tylko przy pierwszej): A '+Math.round(A.duration)+' s, B '+Math.round(B.duration)+' s');
  const y=C.trlDurAll(mk(PLQ,L=>[{type:'depart',dist:L,dur:L/33.333}]));ok(y&&y.d0!=null&&!y.alts,'jedna trasa (bez alts) – poprawiona, bez listy alts');
  ok(C.trlDurAll(null)===null,'brak trasy – bez błędu');
}
if(C.TRL_C.CH){   // Wersja 730: Szwajcaria, Francja, Dania, Holandia
  ON(false);
  for(const [n,w,cc,exp] of [['CH autostrada',W({mo:1,mw:1,ow:1}),'CH',80],['CH zwykła',W({}),'CH',80],['FR autostrada (do 3,5 t – jak samochód)',W({mo:1,mw:1,ow:1}),'FR',null],['FR zwykła',W({}),'FR',null],
    ['DK autostrada',W({mo:1,mw:1,ow:1}),'DK',80],['DK ekspresowa',W({mw:1,ow:1}),'DK',80],['DK zwykła',W({}),'DK',80],['NL autostrada',W({mo:1,mw:1,ow:1}),'NL',90],['NL ekspresowa',W({mw:1,ow:1}),'NL',90],['NL zwykła',W({}),'NL',80]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'730 zestaw do 3,5 t – '+n.padEnd(40)+' '+v)}
  ON(true);
  for(const [n,w,cc,exp] of [['FR autostrada',W({mo:1,mw:1,ow:1}),'FR',90],['FR ekspresowa',W({mw:1,ow:1}),'FR',90],['FR zwykła',W({}),'FR',80],['DK autostrada',W({mo:1,mw:1,ow:1}),'DK',80],['DK ekspresowa',W({mw:1,ow:1}),'DK',70],['DK zwykła',W({}),'DK',70],
    ['CH autostrada (bez zmian)',W({mo:1,mw:1,ow:1}),'CH',80],['NL autostrada (bez zmian)',W({mo:1,mw:1,ow:1}),'NL',90]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'730 zestaw cięższy – '+n.padEnd(30)+' '+v)}
  ON(false);
  ok(C.trlTx('FR')===''&&C.bdTx('FR')==='Limity: '+C.CTRY_LIM_T.FR+'. Fotoradary: bez ostrzeżeń (zakaz).','Francja, zestaw do 3,5 t – przypomnienie jak bez przyczepy');
  ok(C.bdTx('CH')==='Limity z przyczepą: 80 poza zabudową i na autostradach. Fotoradary: bez ostrzeżeń (zakaz).','Szwajcaria: '+JSON.stringify(C.bdTx('CH')));
  ok(C.bdTx('NL')==='Limity z przyczepą: 80 poza zabudową, 90 na autostradach.','Holandia: '+JSON.stringify(C.bdTx('NL')));
  ok(C.bdTx('DK')==='Limity z przyczepą: 80 poza zabudową i na autostradach.','Dania: '+JSON.stringify(C.bdTx('DK')));
  ON(true);
  ok(C.bdTx('FR')==='Limity z przyczepą: 80 poza zabudową, 90 na autostradach. Fotoradary: bez ostrzeżeń (zakaz).','Francja, zestaw cięższy: '+JSON.stringify(C.bdTx('FR')));
  ok(C.bdTx('DK')==='Limity z przyczepą: 70 poza zabudową, 80 na autostradach.','Dania, zestaw cięższy: '+JSON.stringify(C.bdTx('DK')));
  ON(false);
  if(C.trlDur){const co=[[2.20,48.80],[3.00,48.50]];let L=0;for(let i=1;i<co.length;i++)L+=dist(co[i-1][1],co[i-1][0],co[i][1],co[i][0]);
    const r={geometry:{coordinates:co},distance:L,duration:L/36,steps:[{type:'depart',dist:L,dur:L/36}]};C.trlDur(r);ok(Math.abs(r.duration-L/36)<1e-6,'Francja, zestaw do 3,5 t – czas bez zmian');
    ON(true);const r2={geometry:{coordinates:co},distance:L,duration:L/36,steps:[{type:'depart',dist:L,dur:L/36}]};C.trlDur(r2);ok(Math.abs(r2.duration-L/25)<1e-6,'Francja, zestaw cięższy – 130 → 90 km/h');ON(false)}
}
if(C.TRL_C.RO){   // Wersja 733: Bośnia i Hercegowina, Serbia, Czarnogóra, Macedonia Północna, Bułgaria, Rumunia
  ON(false);
  for(const [n,w,cc,exp] of [['BA autostrada',W({mo:1,mw:1,ow:1}),'BA',80],['BA zwykła',W({}),'BA',80],['RS autostrada',W({mo:1,mw:1,ow:1}),'RS',80],['RS ekspresowa',W({mw:1,ow:1}),'RS',80],['ME zwykła',W({}),'ME',80],
    ['MK autostrada',W({mo:1,mw:1,ow:1}),'MK',80],['BG autostrada',W({mo:1,mw:1,ow:1}),'BG',100],['BG ekspresowa (ostrożnie)',W({mw:1,ow:1}),'BG',70],['BG zwykła',W({}),'BG',70],
    ['RO autostrada',W({mo:1,mw:1,ow:1}),'RO',120],['RO ekspresowa',W({mw:1,ow:1}),'RO',90],['RO zwykła',W({}),'RO',80],['XK (bez danych)',W({mo:1,mw:1,ow:1}),'XK',null],['GR (bez danych)',W({mo:1,mw:1,ow:1}),'GR',null]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'733 '+n.padEnd(34)+' '+v)}
  for(const [k,exp] of [['BG','Limity z przyczepą: 70 poza zabudową, 100 na autostradach. Potrzebna e‑winieta.'],['RO','Limity z przyczepą: 80 poza zabudową, 120 na autostradach. Potrzebna e‑winieta (rovinieta).'],
    ['RS','Limity z przyczepą: 80 poza zabudową i na autostradach.'],['BA','Limity z przyczepą: 80 poza zabudową i na autostradach.']])ok(C.bdTx(k)===exp,'733 przypomnienie '+k+': '+JSON.stringify(C.bdTx(k)));
  ok(C.bdTx('RS','XK')==='Limity z przyczepą: 80 poza zabudową i na autostradach. Serbia może nie wpuścić z Kosowa.','733 Kosowo → Serbia z przyczepą: '+JSON.stringify(C.bdTx('RS','XK')));
}
if(C.TRL_C.BE){   // Wersja 733: Litwa, Szwecja, Belgia (krótki opis sb)
  ON(false);
  for(const [n,w,cc,exp] of [['LT autostrada',W({mo:1,mw:1,ow:1}),'LT',90],['LT zwykła',W({}),'LT',90],['LV ekspresowa',W({mw:1,ow:1}),'LV',90],['LV zwykła',W({}),'LV',80],['LU autostrada',W({mo:1,mw:1,ow:1}),'LU',90],['LU ekspresowa (ostrożnie)',W({mw:1,ow:1}),'LU',75],['LU zwykła',W({}),'LU',75],['SE autostrada',W({mo:1,mw:1,ow:1}),'SE',80],['SE zwykła',W({}),'SE',80],['NO autostrada',W({mo:1,mw:1,ow:1}),'NO',80],['FI autostrada',W({mo:1,mw:1,ow:1}),'FI',80],['FI zwykła',W({}),'FI',80],['BE autostrada (do 3,5 t – jak samochód)',W({mo:1,mw:1,ow:1}),'BE',null],['BE zwykła',W({}),'BE',null]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'733 '+n.padEnd(40)+' '+v)}
  ok(C.trlTx('BE')===''&&C.bdTx('BE')==='Limity: '+C.CTRY_LIM_T.BE+'.','733 Belgia do 3,5 t – przypomnienie jak bez przyczepy: '+JSON.stringify(C.bdTx('BE')));
  ok(C.bdTx('LT')==='Limity z przyczepą: 90 poza zabudową i na autostradach.'&&C.bdTx('SE')==='Limity z przyczepą: 80 poza zabudową i na autostradach.','733 Litwa, Szwecja: '+C.bdTx('LT')+' / '+C.bdTx('SE'));
  ON(true);
  for(const [n,w,cc,exp] of [['BE autostrada',W({mo:1,mw:1,ow:1}),'BE',90],['BE ekspresowa',W({mw:1,ow:1}),'BE',90],['BE zwykła (jak samochód, najwyżej 90)',W({}),'BE',90]]){const v=C.trlCap(cc,C.trlCls(w,cc));ok(v===exp,'733 cięższy '+n.padEnd(38)+' '+v)}
  ok(C.trlTx('BE')==='90 na autostradach i drogach ekspresowych'&&C.bdTx('BE')==='Limity z przyczepą: 90 na autostradach i drogach ekspresowych.','733 Belgia, cięższy – własny krótki opis: '+JSON.stringify(C.bdTx('BE')));
  ok(C.trlTx('AT')==='70 poza zabudową, 80 na autostradach','733 Austria, cięższy – opis z liczb (bez s/sb): '+C.trlTx('AT'));
  ON(false);
}
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
