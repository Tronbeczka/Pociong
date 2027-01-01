// Wersja 720: Grecja i Macedonia Północna – miasta, wybrzeża i wyspy, przejścia graniczne (informacyjnie), trasy do Grecji (przez Serbię i Macedonię, przez Bułgarię), limity, alkohol, zima, czas, Zielona Karta
global.$=id=>(global.__el||{})[id]||null;
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/kraje5_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('function parseMax(')+'\n'+
  grab('const CTRY_LIM=')+'\n'+grab('const CTRY_LIM_T=')+'\n'+grab('const ALC_C=')+'\n'+grab('const WT_C=')+'\n'+grab('const VIG_RB=')+'\n'+grab('function wtIn(')+'\n'+grab('function bdTx(')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+
  (L.some(l=>l.startsWith('const GC_C='))?'\n'+grab('const GC_C='):'\nconst GC_C={};')+(L.some(l=>l.startsWith('const INS_C='))?'\n'+grab('const INS_C=')+'\n'+grab('const WARN_C='):'\nconst INS_C={},WARN_C={};')+(L.some(l=>l.startsWith('const TRL_C='))?'\n'+grab('const TRL_C=')+'\n'+['trlOn','trlHv','trlCC','trlCls','trlCap','trlTx'].map(n=>grab('function '+n+'(')).join('\n'):'\nconst TRL_C={};function trlOn(){return false}')+'\nmodule.exports={GC_C,INS_C,WARN_C,TRL_C,ctryAt,ctrySure,ctryBd,ctryList,ctryVia,limMw,limDefCtry,parseMax,CTRY_LIM,CTRY_LIM_T,CTRY_NM,CTRY_GEN,ALC_C,WT_C,CAM_BAN,camBanAt,wtIn,bdTx,tzTx};');
const N723=L.some(l=>l.includes("ME:'Czarnogóra'"));   // od 723 – Czarnogóra i Albania w obrysach
const N726=L.some(l=>l.includes("XK:'Kosowo'"));   // od 726 – Kosowo w obrysach
const N732=L.some(l=>l.includes("'gr:urban':30"));   // od 732 – Grecja: w zabudowie 30 (od 1 I 2026)
const C=require('/tmp/nodect/kraje5_m.js');let bad=0;const ok=(c,m)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+m)};

const P=[['Ateny',37.984,23.728,'GR'],['Saloniki (nad morzem)',40.640,22.944,'GR'],['Patras (nad morzem)',38.246,21.735,'GR'],['Joannina',39.665,20.853,'GR'],['Larisa',39.639,22.419,'GR'],
 ['Heraklion (Kreta)',35.339,25.144,'GR'],['Rodos (wyspa)',36.434,28.217,'GR'],['Korfu (wyspa)',39.624,19.921,'GR'],['Aleksandropolis',40.849,25.874,'GR'],['Kawala',40.937,24.413,'GR'],
 ['Skopje',41.998,21.425,'MK'],['Ochryda',41.117,20.802,'MK'],['Bitola',41.031,21.334,'MK'],['Kumanowo',42.132,21.714,'MK'],['Gewgelija',41.141,22.502,'MK'],
 ['Nisz (RS)',43.320,21.896,'RS'],['Sofia (BG)',42.698,23.322,'BG'],['Tirana (AL – poza; od 723 – w obrysach)',41.327,19.819,N723?'AL':null],['Prisztina (XK – poza; od 726 – w obrysach)',42.663,21.166,N726?'XK':null],['Stambuł (TR – poza)',41.008,28.978,null],
 ['Edirne (TR – poza)',41.677,26.555,null],['Podgorica (ME – poza; od 723 – w obrysach)',42.441,19.263,N723?'ME':null],['Morze Egejskie',38.5,25.0,null],['Morze Jońskie',38.5,19.0,null]];
for(const [n,la,lo,exp] of P){const k=C.ctryAt(la,lo);ok(k===exp,n.padEnd(28)+' '+JSON.stringify(k)+' oczekiwane '+JSON.stringify(exp))}
for(const [n,la,lo,exp] of [['Bogorodica MK / Ewzoni GR (przejście)',41.130,22.540,null],['Kulata BG / Promachonas GR',41.395,23.370,null],['Tabanowce MK / Preszewo RS',42.205,21.700,null],['Kipi GR / İpsala TR',40.925,26.320,null]]){const k=C.ctryAt(la,lo);console.log('  inf  przejście: '+n.padEnd(40)+' '+JSON.stringify(k)+' pewny: '+JSON.stringify(C.ctrySure(la,lo)))}
const line=(Q)=>{const co=[];for(let i=1;i<Q.length;i++){for(let k=0;k<60;k++){const t=k/60;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);return {geometry:{coordinates:co}}};
for(const [n,Q,exp] of [['Wrocław→Ostrawa→Budapeszt→Belgrad→Nisz→Skopje→Saloniki',[[51.10,17.03],[49.20,18.74],[47.50,19.04],[46.10,19.67],[44.79,20.45],[43.32,21.90],[42.55,21.90],[42.00,21.43],[41.47,22.07],[41.14,22.51],[40.64,22.94]],' · kraje: Polska → Czechy → Słowacja → Węgry → Serbia → Macedonia Północna → Grecja'],
  ['Sofia→Kulata→Saloniki',[[42.70,23.32],[42.02,23.10],[41.42,23.35],[41.39,23.37],[41.08,23.55],[40.64,22.94]],' · kraje: Bułgaria → Grecja'],
  ['Saloniki→Ateny (tylko Grecja)',[[40.64,22.94],[39.64,22.42],[38.90,22.43],[38.40,23.20],[37.98,23.73]],'']]){const v=C.ctryVia(line(Q));ok(v===exp,n+' '+JSON.stringify(v))}
for(const [cc,exp] of [['GR',130],['MK',130]]){const v=C.limMw(cc,'A1');ok(v===exp,'limMw '+cc+' '+v)}
for(const [cc,urb,exp] of [['GR',false,90],['GR',true,N732?null:50],['MK',false,null],['MK',true,50]]){const v=C.limDefCtry(cc,'pr',urb,41,22);ok(v===exp,'limDefCtry '+cc+(urb?' w zabudowie ':' poza zabudową ')+v)}
for(const [t,exp] of [['GR:urban',N732?30:50],['GR:rural',90],['GR:motorway',130],['MK:urban',50],['MK:motorway',130],['MK:rural',null]]){const v=C.parseMax(t);ok(v===exp,'parseMax '+t+' '+v)}
for(const k of ['GR','MK'])ok(C.CTRY_LIM[k]&&C.CTRY_LIM_T[k]&&C.CTRY_NM[k]&&C.CTRY_GEN[k]&&C.ALC_C[k]&&C.WT_C[k],'dane '+k+': '+C.CTRY_NM[k]+' / do '+C.CTRY_GEN[k]+' / '+C.CTRY_LIM_T[k]+' / '+C.ALC_C[k]);
ok(!!C.GC_C.MK&&!C.GC_C.GR&&Object.keys(C.GC_C).length===(N723?2:1),'Zielona Karta: Macedonia Północna (od 723 także Albania), nie Grecja');
ok(C.bdTx('MK')==='Limity: 50 w zabudowie, 80–90 poza, 130 na autostradach. Potrzebna Zielona Karta.','przypomnienie MK: '+JSON.stringify(C.bdTx('MK')));
ok(C.bdTx('GR')===(N732?'Limity: 30 w zabudowie (szersze ulice 50), 90 poza, 130 na autostradach.':'Limity: 50 w zabudowie, 90 poza, 130 na autostradach.'),'przypomnienie GR: '+JSON.stringify(C.bdTx('GR')));
for(const [k,d,exp] of [['GR','2026-09-30',false],['GR','2026-10-01',true],['GR','2027-04-30',true],['GR','2027-05-01',false],['MK','2026-11-14',false],['MK','2026-11-15',true],['MK','2027-03-15',true],['MK','2027-03-16',false]]){const v=C.wtIn(k,new Date(d+'T12:00:00'));ok(v===exp,'zima '+k+' '+d+' '+v)}
for(const [k,exp] of [['GR','o godzinę później niż w Polsce'],['MK','']])for(const d of ['2027-01-15T10:00:00Z','2027-07-15T10:00:00Z','2027-03-28T01:30:00Z','2027-10-31T01:30:00Z']){const v=C.tzTx(k,new Date(d));ok(v===exp,'czas '+k+' '+d+' '+JSON.stringify(v))}
for(const k of ['GR','MK'])ok(!/Fotoradary/.test(C.bdTx(k)),'fotoradary bez zakazu: '+k);
if(N732)for(const [k,urb,exp] of [['rs',false,30],['rs',true,30],['tr',true,30],['sc',true,null],['pr',false,90]]){const v=C.limDefCtry('GR',k,urb,38,23.7);ok(v===exp,'732 Grecja limDefCtry '+k+(urb?' w zabudowie ':' poza zabudową ')+v)}   // 732
let t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(35+Math.random()*36,-5+Math.random()*36);console.log('ctryAt ×20000:',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(49+Math.random()*6,14+Math.random()*10);console.log('ctryAt ×20000 (Polska i okolice):',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<2000;i++)C.ctryBd(35+Math.random()*36,-5+Math.random()*36);console.log('ctryBd ×2000:',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
