// Wersja 703: nowe kraje (HR, IT, BA, RS, RO, BG) – miasta, przejścia graniczne, trasy po prostej, szybkość
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const N720=L.some(l=>l.includes("GR:'Grecja'"));   // od 720 – Grecja i Macedonia Północna w obrysach
const N723=L.some(l=>l.includes("ME:'Czarnogóra'"));   // od 723 – Czarnogóra i Albania w obrysach
const N726=L.some(l=>l.includes("XK:'Kosowo'"));   // od 726 – Kosowo w obrysach
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/kraje2_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('const CTRY_LIM=')+'\n'+grab('const ALC_C=')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+'\nmodule.exports={ctryAt,ctrySure,ctryList,ctryVia,limMw,limDefCtry,CTRY_LIM,CTRY_NM,CTRY_GEN,ALC_C,CTRY_TZ,tzTx};');
const C=require('/tmp/kraje2_m.js');let bad=0;
const P=[['Zagrzeb',45.815,15.982,'HR'],['Split',43.508,16.440,'HR'],['Dubrownik',42.650,18.094,'HR'],['Rijeka',45.327,14.442,'HR'],['Pula',44.866,13.850,'HR'],['Krk (wyspa)',45.03,14.57,'HR'],
 ['Sarajewo',43.856,18.413,'BA'],['Mostar',43.343,17.808,'BA'],['Belgrad',44.817,20.457,'RS'],['Nowy Sad',45.251,19.837,'RS'],
 ['Bukareszt',44.427,26.103,'RO'],['Oradea',47.072,21.921,'RO'],['Timișoara',45.749,21.227,'RO'],['Konstanca',44.173,28.638,'RO'],
 ['Sofia',42.698,23.322,'BG'],['Warna',43.214,27.915,'BG'],['Burgas',42.504,27.463,'BG'],['Ruse',43.848,25.954,'BG'],['Giurgiu',43.903,25.970,'RO'],
 ['Rzym',41.903,12.496,'IT'],['Mediolan',45.464,9.190,'IT'],['Triest',45.650,13.777,'IT'],['Vipiteno',46.897,11.430,'IT'],['Tarvisio',46.505,13.578,'IT'],
 ['Lugano (CH)',46.004,8.951,'CH'],['Lublana (SI)',46.056,14.506,'SI'],['Gorizia IT (przy granicy – obrysy: SI, znane ograniczenie)',45.940,13.620,'SI'],['Nova Gorica SI',45.956,13.648,'SI'],
 ['Szeged HU',46.253,20.141,'HU'],['Subotica RS',46.100,19.667,'RS'],['Nagylak HU (wieś przy granicy – obrysy: RO, znane ograniczenie)',46.170,20.716,'RO'],['Arad RO',46.186,21.312,'RO'],
 ['Neum BA',42.923,17.616,'BA'],['Hel PL (od 703 – pas morza)',54.608,18.801,'PL'],['Kosowo (Prisztina)',42.663,21.165,N726?'XK':null],['Czarnogóra (Podgorica)',42.441,19.263,N723?'ME':null],['Macedonia (Skopje)',41.997,21.428,N720?'MK':null],['Grecja (Saloniki)',40.640,22.944,N720?'GR':null],   // od 720 – w obrysach

 ['Mołdawia (Kiszyniów)',47.010,28.863,null],['Ukraina (Użhorod)',48.621,22.288,null],['Morze Adriatyckie',43.0,15.5,null],['Wenecja (laguna, miasto)',45.438,12.336,'IT']];
for(const [n,la,lo,exp] of P){const k=C.ctryAt(la,lo);const ok=k===exp;if(!ok)bad++;console.log((ok?'OK   ':'BŁĄD ')+n.padEnd(26),JSON.stringify(k),'oczekiwane',JSON.stringify(exp),'pewny:',JSON.stringify(C.ctrySure(la,lo)))}
const line=(Q)=>{const co=[];for(let i=1;i<Q.length;i++){for(let k=0;k<20;k++){const t=k/20;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);return {geometry:{coordinates:co}}};
for(const [n,Q,exp] of [['Wrocław→Wiedeń→Lublana→Zagrzeb→Karlowac→Gospić→Zadar→Split',[[51.10,17.03],[48.21,16.37],[46.06,14.51],[45.81,15.98],[45.49,15.55],[44.55,15.37],[44.12,15.45],[43.51,16.44]],' · kraje: Polska → Czechy → Austria → Słowenia → Chorwacja'],
  ['Zagrzeb→Split po prostej (przez Bośnię)',[[45.81,15.98],[43.51,16.44]],' · kraje: Chorwacja → Bośnia i Hercegowina'],
  ['Wrocław→Wenecja',[[51.10,17.03],[45.44,12.33]],' · kraje: Polska → Czechy → Austria → Włochy'],
  ['Kraków→Budapeszt→Belgrad→Sofia',[[50.06,19.94],[47.50,19.04],[44.82,20.46],[42.70,23.32]],' · kraje: Polska → Słowacja → Węgry → Serbia → Bułgaria'],
  ['Budapeszt→Arad→Bukareszt→Warna',[[47.50,19.04],[46.19,21.31],[44.43,26.10],[43.21,27.92]],' · kraje: Węgry → Rumunia → Bułgaria'],
  ['Split→Neum→Dubrownik (przez Bośnię)',[[43.51,16.44],[43.05,17.43],[42.93,17.62],[42.65,18.09]],' · kraje: Chorwacja → Bośnia i Hercegowina']]){
  const v=C.ctryVia(line(Q));const ok=v===exp;if(!ok)bad++;console.log((ok?'OK   ':'BŁĄD ')+n,JSON.stringify(v))}
for(const [cc,exp] of [['HR',130],['IT',130],['BA',130],['RS',130],['RO',130],['BG',140]]){const v=C.limMw(cc,'A1');if(v!==exp)bad++;console.log((v===exp?'OK   ':'BŁĄD ')+'limMw '+cc,v)}
for(const [cc,exp] of [['HR',90],['IT',90],['BA',80],['RS',80],['RO',90],['BG',90]]){const v=C.limDefCtry(cc,'pr',false);if(v!==exp)bad++;console.log((v===exp?'OK   ':'BŁĄD ')+'limDefCtry '+cc,v)}
for(const k of ['HR','IT','BA','RS','RO','BG'])if(!C.CTRY_LIM[k]||!C.CTRY_NM[k]||!C.CTRY_GEN[k]||!C.ALC_C[k]){bad++;console.log('BŁĄD brak danych',k)}
for(const [k,exp] of [['RO','o godzinę później niż w Polsce'],['BG','o godzinę później niż w Polsce'],['HR',''],['IT','']]){const v=C.tzTx(k,new Date('2027-07-15T10:00:00Z'));if(v!==exp)bad++;console.log((v===exp?'OK   ':'BŁĄD ')+'czas '+k,JSON.stringify(v))}
const t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(40+Math.random()*16,7+Math.random()*22);console.log('ctryAt ×20000:',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
