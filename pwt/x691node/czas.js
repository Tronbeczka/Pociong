// Wersja 702: różnica czasu (tzTx) – Litwa o godzinę później niż Polska przez cały rok (także w dni zmiany czasu), inne kraje – bez dopisku
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const code=L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+'\nmodule.exports={tzTx,tzMin};';
fs.writeFileSync('/tmp/czas_m.js',code);const V=require('/tmp/czas_m.js');
let bad=0;const ok=(n,c,v)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+n,v===undefined?'':JSON.stringify(v))};
for(const s of ['2027-01-15T10:00:00Z','2027-07-15T10:00:00Z','2027-03-28T00:30:00Z','2027-03-28T01:30:00Z','2027-10-31T00:30:00Z','2027-10-31T01:30:00Z','2026-12-31T23:30:00Z']){
  const d=new Date(s);ok('Litwa '+s,V.tzTx('LT',d)==='o godzinę później niż w Polsce',V.tzTx('LT',d))}
for(const k of ['CZ','DE','AT','SK','HU','SI','CH','PL'])ok(k+' – bez dopisku',V.tzTx(k,new Date('2027-01-15T10:00:00Z'))==='');
ok('Warszawa zimą +60 min',V.tzMin('Europe/Warsaw',new Date('2027-01-15T10:00:00Z'))===60,V.tzMin('Europe/Warsaw',new Date('2027-01-15T10:00:00Z')));
ok('Wilno latem +180 min',V.tzMin('Europe/Vilnius',new Date('2027-07-15T10:00:00Z'))===180,V.tzMin('Europe/Vilnius',new Date('2027-07-15T10:00:00Z')));
ok('nieznana strefa – null',V.tzMin('Europe/Atlantyda',new Date())===null);
ok('zła data – pusto',V.tzTx('LT',new Date('x'))==='');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
