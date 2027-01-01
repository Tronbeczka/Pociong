// Wersja 723: Czarnogóra i Albania – miasta i wybrzeża, Kosowo poza obsługiwanymi, przejścia (informacyjnie), trasy (Dubrownik → Kotor, Podgorica → Tirana, Skopje → Tirana), limity (Albania w zabudowie 40), alkohol, zima, Zielona Karta (Albania – tak, Czarnogóra – nie)
global.$=id=>(global.__el||{})[id]||null;
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/kraje6_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('function parseMax(')+'\n'+
  grab('const CTRY_LIM=')+'\n'+grab('const CTRY_LIM_T=')+'\n'+grab('const ALC_C=')+'\n'+grab('const WT_C=')+'\n'+grab('const VIG_RB=')+'\n'+grab('function wtIn(')+'\n'+grab('function bdTx(')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+
  (L.some(l=>l.startsWith('const GC_C='))?'\n'+grab('const GC_C='):'\nconst GC_C={};')+(L.some(l=>l.startsWith('const INS_C='))?'\n'+grab('const INS_C=')+'\n'+grab('const WARN_C='):'\nconst INS_C={},WARN_C={};')+(L.some(l=>l.startsWith('const TRL_C='))?'\n'+grab('const TRL_C=')+'\n'+['trlOn','trlHv','trlCC','trlCls','trlCap','trlTx'].map(n=>grab('function '+n+'(')).join('\n'):'\nconst TRL_C={};function trlOn(){return false}')+'\nmodule.exports={GC_C,INS_C,WARN_C,TRL_C,ctryAt,ctrySure,ctryBd,ctryList,ctryVia,limMw,limDefCtry,parseMax,CTRY_LIM,CTRY_LIM_T,CTRY_NM,CTRY_GEN,ALC_C,WT_C,CAM_BAN,camBanAt,wtIn,bdTx,tzTx};');
const N726=L.some(l=>l.includes("XK:'Kosowo'"));   // od 726 – Kosowo w obrysach
const C=require('/tmp/nodect/kraje6_m.js');let bad=0;const ok=(c,m)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+m)};


const P=[['Podgorica',42.441,19.263,'ME'],['Kotor (nad zatoką)',42.425,18.771,'ME'],['Budva (nad morzem)',42.287,18.840,'ME'],['Bar (nad morzem)',42.093,19.100,'ME'],['Żabljak',43.154,19.123,'ME'],['Herceg Novi',42.453,18.537,'ME'],
 ['Tirana',41.327,19.819,'AL'],['Szkodra',42.068,19.512,'AL'],['Durrës (nad morzem)',41.324,19.452,'AL'],['Wlora (nad morzem)',40.466,19.490,'AL'],['Saranda (nad morzem)',39.875,20.005,'AL'],['Korcza',40.618,20.781,'AL'],
 ['Prisztina (Kosowo – poza; od 726 – w obrysach)',42.663,21.166,N726?'XK':null],['Prizren (Kosowo – poza; od 726 – w obrysach)',42.213,20.740,N726?'XK':null],['Dubrownik (HR)',42.650,18.094,'HR'],['Trebinje (BA)',42.712,18.344,'BA'],['Ochryda (MK)',41.117,20.802,'MK'],['Joannina (GR)',39.665,20.853,'GR'],
 ['Morze Adriatyckie',42.0,18.0,null],['Korfu (GR)',39.624,19.921,'GR']];
for(const [n,la,lo,exp] of P){const k=C.ctryAt(la,lo);ok(k===exp,n.padEnd(28)+' '+JSON.stringify(k)+' oczekiwane '+JSON.stringify(exp))}
for(const [n,la,lo] of [['Debeli Brijeg HR/ME',42.474,18.452],['Hani i Hotit ME/AL',42.322,19.441],['Qafë Thanë MK/AL',41.140,20.605],['Kakavia AL/GR',39.924,20.322],['Murino ME / Kosowo',42.66,19.90]]){console.log('  inf  przejście: '+n.padEnd(26)+' '+JSON.stringify(C.ctryAt(la,lo))+' pewny: '+JSON.stringify(C.ctrySure(la,lo)))}
const line=(Q)=>{const co=[];for(let i=1;i<Q.length;i++){for(let k=0;k<60;k++){const t=k/60;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);return {geometry:{coordinates:co}}};
for(const [n,Q,exp] of [['Dubrownik→Herceg Novi→Kotor',[[42.65,18.09],[42.56,18.27],[42.47,18.45],[42.45,18.53],[42.51,18.69],[42.42,18.77]],' · kraje: Chorwacja → Czarnogóra'],
  ['Podgorica→Szkodra→Tirana',[[42.44,19.26],[42.37,19.33],[42.32,19.44],[42.07,19.51],[41.33,19.82]],' · kraje: Czarnogóra → Albania'],
  ['Skopje→Struga→Elbasan→Tirana',[[42.00,21.43],[41.80,20.90],[41.18,20.68],[41.14,20.60],[41.11,20.08],[41.33,19.82]],' · kraje: Macedonia Północna → Albania']]){const v=C.ctryVia(line(Q));ok(v===exp,n+' '+JSON.stringify(v))}
for(const [cc,exp] of [['AL',110],['ME',null]]){const v=C.limMw(cc,'A1');ok(v===exp,'limMw '+cc+' '+v)}
for(const [cc,k,urb,exp] of [['AL','pr',false,80],['AL','pr',true,40],['AL','rs',false,40],['ME','pr',false,80],['ME','pr',true,50]]){const v=C.limDefCtry(cc,k,urb,42,19.5);ok(v===exp,'limDefCtry '+cc+' '+k+(urb?' w zabudowie ':' poza zabudową ')+v)}
for(const [t,exp] of [['AL:urban',40],['AL:rural',80],['AL:motorway',110],['ME:urban',50],['ME:rural',80]]){const v=C.parseMax(t);ok(v===exp,'parseMax '+t+' '+v)}
for(const k of ['ME','AL'])ok(C.CTRY_LIM[k]&&C.CTRY_LIM_T[k]&&C.CTRY_NM[k]&&C.CTRY_GEN[k]&&C.ALC_C[k]&&C.WT_C[k],'dane '+k+': '+C.CTRY_NM[k]+' / do '+C.CTRY_GEN[k]+' / '+C.CTRY_LIM_T[k]+' / '+C.ALC_C[k]);
ok(!!C.GC_C.AL&&!!C.GC_C.MK&&!C.GC_C.ME&&Object.keys(C.GC_C).length===2,'Zielona Karta: Albania i Macedonia Północna, nie Czarnogóra');
ok(C.bdTx('AL')==='Limity: 40 w zabudowie, 80–90 poza, 110 na autostradach. Potrzebna Zielona Karta.','przypomnienie AL: '+JSON.stringify(C.bdTx('AL')));
ok(C.bdTx('ME')==='Limity: 50 w zabudowie, 80 poza, 100 na drogach ekspresowych.','przypomnienie ME: '+JSON.stringify(C.bdTx('ME')));
for(const [k,d,exp] of [['ME','2026-11-14',false],['ME','2026-11-15',true],['ME','2027-04-01',true],['ME','2027-04-02',false],['AL','2026-10-31',false],['AL','2026-11-01',true],['AL','2027-04-30',true],['AL','2027-05-01',false]]){const v=C.wtIn(k,new Date(d+'T12:00:00'));ok(v===exp,'zima '+k+' '+d+' '+v)}
for(const k of ['ME','AL'])for(const d of ['2027-01-15T10:00:00Z','2027-07-15T10:00:00Z']){const v=C.tzTx(k,new Date(d));ok(v==='','czas '+k+' '+d+' '+JSON.stringify(v))}
let t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(35+Math.random()*36,-5+Math.random()*36);console.log('ctryAt ×20000:',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(49+Math.random()*6,14+Math.random()*10);console.log('ctryAt ×20000 (Polska i okolice):',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
