// Wersja 699: przejazdy za granicą i przy granicy (xAbrK) – 'ab' za granicą, 'bd' do ok. 2 km od granicy lądowej, '' w Polsce
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/xabr_m.js',L.slice(a,b).join('\n')+'\nmodule.exports={xAbrK,xAbrTx};');const C=require('/tmp/xabr_m.js');
let bad=0;
for(const [n,la,lo,exp] of [['Hradec Králové',50.21,15.83,'ab'],['Náchod (ok. 2,9 km od granicy)',50.40,16.16,'ab'],['Görlitz, dworzec (ok. 0,5 km)',51.1465,14.9750,'bd'],
  ['Český Těšín (obrysy: Polska)',49.745,18.622,'bd'],['Wrocław',51.1079,17.0385,''],['Zgorzelec (ok. 1,6 km)',51.1495,15.0045,'bd'],['Gdynia nad morzem',54.52,18.54,''],
  ['Hel (poza obrysami)',54.60,18.80,''],['Świnoujście (obrysy: granica ok. 3,6 km dalej niż naprawdę – znane ograniczenie)',53.91,14.25,''],['Cieszyn (obrysy: ok. 1,8 km)',49.749,18.632,'bd'],['Racibórz (ok. 8 km)',50.09,18.22,''],['Kraków',50.06,19.94,''],['Kowno',54.90,23.90,'ab'],['Berlin',52.52,13.40,'ab']]){
  const k=C.xAbrK({lat:la,lon:lo});if(k!==exp)bad++;console.log((k===exp?'OK   ':'BŁĄD ')+n.padEnd(34),JSON.stringify(k),C.xAbrTx({lat:la,lon:lo})||'(brak pociągów – jak dotąd)')}
const t0=Date.now();for(let i=0;i<2000;i++)C.xAbrK({lat:49+Math.random()*5,lon:14+Math.random()*10});console.log('2000 przejazdów:',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
