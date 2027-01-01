// Wersja 708: Holandia, Belgia, Luksemburg, Dania, Francja – miasta, wybrzeża, miejsca przy granicach, trasy po prostej, limity, alkohol, zima, fotoradary
global.$=id=>(global.__el||{})[id]||null;
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const N715=L.some(l=>l.includes("SE:'Szwecja'"));   // od 715 – Szwecja i Norwegia w obrysach
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/kraje3_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('function parseMax(')+'\n'+grab('function parseMaxL(')+'\n'+
  grab('const CTRY_LIM=')+'\n'+grab('const CTRY_LIM_T=')+'\n'+grab('const ALC_C=')+'\n'+grab('const WT_C=')+'\n'+grab('const VIG_RB=')+'\n'+grab('function wtIn(')+'\n'+grab('function bdTx(')+(L.some(l=>l.startsWith('const GC_C='))?'\n'+grab('const GC_C='):'')+(L.some(l=>l.startsWith('const INS_C='))?'\n'+grab('const INS_C=')+'\n'+grab('const WARN_C='):'\nconst INS_C={},WARN_C={};')+(L.some(l=>l.startsWith('const TRL_C='))?'\n'+grab('const TRL_C=')+'\n'+['trlOn','trlHv','trlCC','trlCls','trlCap','trlTx'].map(n=>grab('function '+n+'(')).join('\n'):'\nconst TRL_C={};function trlOn(){return false}')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+
  '\nmodule.exports={ctryAt,ctrySure,ctryBd,ctryList,ctryVia,limMw,limDefCtry,parseMax,parseMaxL,CTRY_LIM,CTRY_LIM_T,CTRY_NM,CTRY_GEN,ALC_C,WT_C,CAM_BAN,camBanAt,xAbrK,wtIn,bdTx,tzTx};');
const C=require('/tmp/nodect/kraje3_m.js');let bad=0;const ok=(c,m)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+m)};
const P=[['Amsterdam',52.368,4.904,'NL'],['Rotterdam',51.924,4.478,'NL'],['Haga',52.071,4.301,'NL'],['Utrecht',52.091,5.121,'NL'],['Eindhoven',51.442,5.470,'NL'],['Groningen',53.219,6.567,'NL'],
 ['Venlo',51.370,6.172,'NL'],['Maastricht',50.851,5.691,'NL'],['Den Helder (brzeg)',52.956,4.760,'NL'],['Vlissingen (brzeg)',51.443,3.574,'NL'],['Texel (wyspa)',53.05,4.80,'NL'],
 ['Bruksela',50.850,4.352,'BE'],['Antwerpia',51.219,4.403,'BE'],['Gandawa',51.054,3.717,'BE'],['Liège',50.633,5.580,'BE'],['Brugia',51.209,3.225,'BE'],['Ostenda (brzeg)',51.215,2.929,'BE'],
 ['Namur',50.467,4.872,'BE'],['Arlon',49.683,5.817,'BE'],['Eupen',50.630,6.033,'BE'],['Mons',50.454,3.952,'BE'],
 ['Luksemburg (miasto)',49.612,6.132,'LU'],['Ettelbruck',49.848,6.104,'LU'],['Clervaux',50.055,6.031,'LU'],
 ['Kopenhaga (brzeg)',55.676,12.568,'DK'],['Aarhus (brzeg)',56.163,10.204,'DK'],['Odense',55.404,10.402,'DK'],['Aalborg',57.049,9.922,'DK'],['Esbjerg (brzeg)',55.477,8.459,'DK'],['Rønne (Bornholm)',55.101,14.706,'DK'],
 ['Paryż',48.857,2.352,'FR'],['Lyon',45.764,4.836,'FR'],['Marsylia (brzeg)',43.297,5.370,'FR'],['Nicea (brzeg)',43.710,7.262,'FR'],['Lille',50.629,3.057,'FR'],['Calais (brzeg)',50.951,1.859,'FR'],
 ['Brest (brzeg)',48.390,-4.486,'FR'],['Bordeaux',44.838,-0.579,'FR'],['Tuluza',43.605,1.444,'FR'],['Ajaccio (Korsyka)',41.919,8.739,'FR'],['Chamonix',45.924,6.869,'FR'],['Annecy',45.899,6.129,'FR'],
 ['Metz',49.119,6.176,'FR'],['Miluza',47.751,7.336,'FR'],['Strasburg',48.573,7.752,'FR'],
 ['Akwizgran DE',50.775,6.084,'DE'],['Flensburg DE',54.794,9.447,'DE'],['Saarbrücken DE',49.240,6.997,'DE'],['Trewir DE',49.750,6.637,'DE'],['Fryburg DE',47.999,7.842,'DE'],['Kolonia DE',50.938,6.960,'DE'],
 ['Genewa CH',46.204,6.143,'CH'],['Bazylea CH',47.560,7.589,'CH'],['Ventimiglia IT',43.791,7.608,'IT'],['Turyn IT',45.070,7.687,'IT'],
 ['Londyn',51.507,-0.128,null],['Dover',51.128,1.313,null],['Kanał La Manche',50.5,0.5,null],['Morze Północne',54.5,5.5,null],['Barcelona',41.385,2.173,null],['San Sebastián',43.318,-1.981,null],
 ['Malmö',55.605,13.004,N715?'SE':null],['Helsingborg',56.046,12.695,N715?'SE':null],['Göteborg',57.709,11.975,N715?'SE':null],['Oslo',59.914,10.752,N715?'NO':null]];   // od 715 – Szwecja i Norwegia w obrysach
for(const [n,la,lo,exp] of P){const k=C.ctryAt(la,lo);ok(k===exp,n.padEnd(22)+' '+JSON.stringify(k)+' oczekiwane '+JSON.stringify(exp)+' pewny: '+JSON.stringify(C.ctrySure(la,lo)))}
// miejsca tuż przy granicy (do ok. 2 km) – tylko informacyjnie: obrysy mają dokładność ok. 1 km
for(const [n,la,lo,exp] of [['Esch-sur-Alzette LU',49.496,5.981,'LU'],['Padborg DK',54.827,9.362,'DK'],['Kehl DE',48.573,7.815,'DE'],['Saint-Louis FR',47.590,7.560,'FR'],['Menton FR',43.775,7.498,'FR'],
  ['Monako',43.738,7.425,null],['Andora',42.506,1.522,null],['Helsingør DK (cieśnina)',56.036,12.614,'DK'],['Vaals NL',50.771,6.019,'NL'],['Kerkrade NL',50.866,6.063,'NL']]){const k=C.ctryAt(la,lo);console.log((k===exp?'  ok ':'  inf')+' przy granicy: '+n.padEnd(24)+' '+JSON.stringify(k)+' (oczekiwane '+JSON.stringify(exp)+')')}
const line=(Q)=>{const co=[];for(let i=1;i<Q.length;i++){for(let k=0;k<40;k++){const t=k/40;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);return {geometry:{coordinates:co}}};
for(const [n,Q,exp] of [['Wrocław→Berlin→Amsterdam',[[51.10,17.03],[52.52,13.40],[52.37,4.90]],' · kraje: Polska → Niemcy → Holandia'],
  ['Kolonia→Lichtenbusch→Liège→Bruksela→Paryż',[[50.94,6.96],[50.71,6.13],[50.63,5.57],[50.85,4.35],[48.86,2.35]],' · kraje: Niemcy → Belgia → Francja'],
  ['Frankfurt→Trewir→Luksemburg→Metz→Paryż',[[50.11,8.68],[49.75,6.64],[49.61,6.13],[49.12,6.18],[48.86,2.35]],' · kraje: Niemcy → Luksemburg → Francja'],
  ['Hamburg→Ellund–Frøslev→Kolding→Aarhus',[[53.55,9.99],[54.70,9.38],[54.83,9.33],[55.49,9.47],[56.16,10.20]],' · kraje: Niemcy → Dania'],
  ['Wrocław→Drezno→Frankfurt→Saarbrücken→Metz→Paryż',[[51.10,17.03],[51.05,13.74],[50.11,8.68],[49.24,7.00],[49.12,6.18],[48.86,2.35]],' · kraje: Polska → Niemcy → Francja'],
  ['Paryż→Lyon→Marsylia (tylko Francja)',[[48.86,2.35],[45.76,4.84],[43.30,5.37]],''],
  ['Amsterdam→Antwerpia→Bruksela',[[52.37,4.90],[51.92,4.48],[51.22,4.40],[50.85,4.35]],' · kraje: Holandia → Belgia'],
  ['Hamburg→Puttgarden–Rødby (prom)→Kopenhaga – odcinek po morzu: bez listy',[[53.55,9.99],[54.50,11.23],[54.65,11.35],[55.68,12.57]],'']]){
  const v=C.ctryVia(line(Q));ok(v===exp,n+' '+JSON.stringify(v))}
{const c=C.ctryList(line([[53.55,9.99],[54.50,11.23],[54.65,11.35],[55.68,12.57]]));ok(c&&c.unk&&c.L.join()==='DE,DK','prom do Danii: kraje DE, DK i odcinek nieznany '+JSON.stringify(c))}
for(const [cc,exp] of [['NL',null],['BE',120],['LU',130],['DK',130],['FR',130],['PL',140],['DE',0]]){const v=C.limMw(cc,'A1');ok(v===exp,'limMw '+cc+' '+v)}
for(const [cc,k,u,la,lo,exp,n] of [['NL','pr',false,52.0,5.0,80,'Holandia poza zabudową'],['DK','pr',false,56.0,9.5,80,'Dania'],['FR','pr',false,47.0,2.0,80,'Francja'],['LU','pr',false,49.8,6.1,90,'Luksemburg'],
  ['BE','pr',false,51.1,4.0,null,'Belgia poza zabudową (Flandria 70, Walonia 90 – bez zgadywania)'],['BE','pr',true,51.219,4.403,50,'Antwerpia w zabudowie'],['BE','rs',false,50.633,5.580,50,'Liège osiedlowa'],
  ['BE','pr',true,50.850,4.352,null,'Bruksela w zabudowie (zwykle 30)'],['BE','rs',false,50.80,4.40,null,'Bruksela osiedlowa'],['BE','pr',true,undefined,undefined,50,'Belgia w zabudowie bez miejsca'],
  ['FR','mw',false,47.0,2.0,null,'Francja – droga szybkiego ruchu bez tagu (bez zgadywania)'],['PL','pr',false,52,19,90,'Polska'],['DE','pr',false,51,10,100,'Niemcy']]){
  const v=C.limDefCtry(cc,k,u,la,lo);ok(v===exp,'limDefCtry '+n+' '+v)}
for(const [t,exp] of [['BE-VLG:rural',70],['BE-WAL:rural',90],['BE-BRU:urban',30],['BE-BRU:rural',70],['BE:zone30',30],['BE:motorway',120],['NL:urban',50],['NL:rural',80],['NL:motorway',null],
  ['LU:rural',90],['DK:rural',80],['DK:motorway',130],['FR:urban',50],['FR:rural',80],['FR:zone30',30],['FR:motorway',130],['PL:rural',90],['DE:motorway',null]]){const v=C.parseMax(t);ok(v===exp,'parseMax '+t+' '+v)}
ok(C.parseMaxL('DE:motorway')===0,'parseMaxL DE:motorway 0');
for(const k of ['NL','BE','LU','DK','FR'])ok(C.CTRY_LIM[k]&&C.CTRY_LIM_T[k]&&C.CTRY_NM[k]&&C.CTRY_GEN[k]&&C.ALC_C[k],'dane '+k+': '+C.CTRY_NM[k]+' / do '+C.CTRY_GEN[k]+' / '+C.CTRY_LIM_T[k]+' / '+C.ALC_C[k]);
for(const [k,d,exp] of [['LU','2027-01-15',true],['LU','2027-04-15',true],['LU','2027-04-16',false],['LU','2027-07-01',false],['FR','2026-11-01',true],['FR','2027-03-31',true],['FR','2027-04-01',false],['FR','2026-10-31',false],
  ['NL','2027-01-15',false],['BE','2027-01-15',false],['DK','2027-01-15',false]]){const v=C.wtIn(k,new Date(d+'T12:00:00'));ok(v===exp,'zima '+k+' '+d+' '+v)}
ok(C.camBanAt(48.857,2.352)==='FR','fotoradary: Paryż – zakaz');ok(C.camBanAt(52.368,4.904)==='','fotoradary: Amsterdam – wolno');ok(C.camBanAt(50.85,4.352)==='','fotoradary: Bruksela – wolno');
ok(C.camBanAt(49.612,6.132)==='','fotoradary: Luksemburg – wolno');ok(C.camBanAt(55.676,12.568)==='','fotoradary: Kopenhaga – wolno');
ok(/Fotoradary: bez ostrzeżeń \(zakaz\)\.$/.test(C.bdTx('FR')),'bdTx FR '+JSON.stringify(C.bdTx('FR')));ok(!/Fotoradary/.test(C.bdTx('NL')),'bdTx NL '+JSON.stringify(C.bdTx('NL')));
for(const k of ['NL','BE','LU','DK','FR'])ok(C.tzTx(k,new Date('2027-07-15T10:00:00Z'))==='','czas '+k+' – jak w Polsce');
for(const [n,la,lo,exp] of [['przejazd w Holandii',52.1,5.1,'ab'],['przejazd we Francji',48.0,2.5,'ab'],['przejazd w Polsce',52.0,19.0,'']]){const v=C.xAbrK({lat:la,lon:lo});ok(v===exp,'xAbrK '+n+' '+JSON.stringify(v))}
let t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(41+Math.random()*17,-5+Math.random()*34);console.log('ctryAt ×20000:',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<2000;i++)C.ctryBd(41+Math.random()*17,-5+Math.random()*34);console.log('ctryBd ×2000:',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
