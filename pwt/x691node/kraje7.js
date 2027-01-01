// Wersja 726: Kosowo – miasta, sąsiednie kraje, przejścia (informacyjnie), trasy (Skopje → Prisztina, Kukës → Prizren → Prisztina, Prisztina → Nisz, Nisz → Skopje bez Kosowa), limity, ubezpieczenie graniczne, uwaga o wjeździe do Serbii, przypomnienia przed granicą
global.$=id=>(global.__el||{})[id]||null;
global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/kraje7_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\n'+grab('function limMw(')+'\n'+grab('function limDefCtry(')+'\n'+grab('function parseMax(')+'\n'+
  grab('const CTRY_LIM=')+'\n'+grab('const CTRY_LIM_T=')+'\n'+grab('const ALC_C=')+'\n'+grab('const WT_C=')+'\n'+grab('const VIG_RB=')+'\n'+grab('function wtIn(')+'\n'+grab('function bdTx(')+'\n'+L.find(l=>l.startsWith('const CTRY_TZ='))+'\n'+grab('function tzMin(')+'\n'+grab('function tzTx(')+
  (L.some(l=>l.startsWith('const GC_C='))?'\n'+grab('const GC_C='):'\nconst GC_C={};')+(L.some(l=>l.startsWith('const INS_C='))?'\n'+grab('const INS_C=')+'\n'+grab('const WARN_C='):'\nconst INS_C={},WARN_C={};')+(L.some(l=>l.startsWith('const TRL_C='))?'\n'+grab('const TRL_C=')+'\n'+['trlOn','trlHv','trlCC','trlCls','trlCap','trlTx'].map(n=>grab('function '+n+'(')).join('\n'):'\nconst TRL_C={};function trlOn(){return false}')+'\nmodule.exports={GC_C,INS_C,WARN_C,TRL_C,ctryAt,ctrySure,ctryBd,ctryList,ctryVia,limMw,limDefCtry,parseMax,CTRY_LIM,CTRY_LIM_T,CTRY_NM,CTRY_GEN,ALC_C,WT_C,CAM_BAN,camBanAt,wtIn,bdTx,tzTx};');
const C=require('/tmp/nodect/kraje7_m.js');let bad=0;const ok=(c,m)=>{if(!c)bad++;console.log((c?'OK   ':'BŁĄD ')+m)};
const P=[['Prisztina',42.663,21.166,'XK'],['Prizren',42.213,20.740,'XK'],['Peć (Peja)',42.659,20.288,'XK'],['Dżakowica (Gjakova)',42.380,20.431,'XK'],['Mitrowica',42.891,20.866,'XK'],
 ['Ferizaj',42.370,21.155,'XK'],['Gnjilane (Gjilan)',42.464,21.469,'XK'],['Podujevo',42.911,21.193,'XK'],
 ['Nisz (RS)',43.321,21.896,'RS'],['Nowy Pazar (RS)',43.137,20.512,'RS'],['Vranje (RS)',42.551,21.900,'RS'],['Preševo (RS)',42.309,21.649,'RS'],['Raška (RS)',43.286,20.614,'RS'],['Kuršumlija (RS)',43.140,21.271,'RS'],
 ['Skopje (MK)',41.996,21.431,'MK'],['Tetowo (MK)',42.010,20.971,'MK'],['Kukës (AL)',42.077,20.421,'AL'],['Rožaje (ME)',42.841,20.166,'ME'],['Plav (ME)',42.597,19.945,'ME']];
for(const [n,la,lo,exp] of P){const k=C.ctryAt(la,lo);ok(k===exp,n.padEnd(24)+' '+JSON.stringify(k)+' oczekiwane '+JSON.stringify(exp))}
for(const [n,la,lo] of [['Merdare XK/RS',43.096,21.259],['Jarinje XK/RS',43.146,20.787],['Hani i Elezit XK/MK',42.151,21.296],['Vërmica XK/AL',42.159,20.566],['Kulla XK/ME',42.803,20.177]]){console.log('  inf  przejście: '+n.padEnd(22)+' '+JSON.stringify(C.ctryAt(la,lo))+' pewny: '+JSON.stringify(C.ctrySure(la,lo))+' do granicy '+Math.round(C.ctryBd(la,lo))+' m')}
const line=(Q)=>{const co=[];for(let i=1;i<Q.length;i++){for(let k=0;k<60;k++){const t=k/60;co.push([Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t,Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t])}}co.push([Q[Q.length-1][1],Q[Q.length-1][0]]);return {geometry:{coordinates:co}}};
for(const [n,Q,exp] of [['Skopje→Hani i Elezit→Ferizaj→Prisztina',[[42.00,21.43],[42.08,21.36],[42.151,21.296],[42.25,21.24],[42.37,21.155],[42.50,21.15],[42.663,21.166]],' · kraje: Macedonia Północna → Kosowo'],
  ['Kukës→Vërmica→Prizren→Prisztina',[[42.077,20.421],[42.12,20.50],[42.159,20.566],[42.20,20.66],[42.213,20.740],[42.33,20.90],[42.50,21.06],[42.663,21.166]],' · kraje: Albania → Kosowo'],
  ['Prisztina→Podujevo→Merdare→Kuršumlija→Prokuplje→Nisz',[[42.663,21.166],[42.80,21.18],[42.911,21.193],[43.00,21.22],[43.096,21.259],[43.140,21.271],[43.234,21.588],[43.321,21.896]],' · kraje: Kosowo → Serbia'],
  ['Nisz→Leskowac→Vranje→Preševo→Kumanowo→Skopje (bez Kosowa)',[[43.32,21.90],[43.00,21.95],[42.70,21.90],[42.55,21.90],[42.31,21.65],[42.13,21.71],[42.00,21.43]],' · kraje: Serbia → Macedonia Północna']]){const r=line(Q);const v=C.ctryVia(r);ok(v===exp,n+' '+JSON.stringify(v));const L=C.ctryList(r);ok(L&&!L.unk,'  bez nieznanego kraju: '+JSON.stringify(L&&L.L))}
ok(C.limMw('XK','R7')===130,'limMw XK '+C.limMw('XK','R7'));
for(const [cc,k,urb,exp] of [['XK','pr',false,80],['XK','pr',true,50],['XK','sc',false,80]]){const v=C.limDefCtry(cc,k,urb,42.6,21.0);ok(v===exp,'limDefCtry '+cc+' '+k+(urb?' w zabudowie':'')+' '+v)}
ok(C.CTRY_NM.XK==='Kosowo'&&C.CTRY_GEN.XK==='Kosowa','nazwy: '+C.CTRY_NM.XK+' / do '+C.CTRY_GEN.XK);
ok(C.CTRY_LIM.XK==='50 w zabudowie, 80 poza, 110 na drogach ekspresowych, 130 na autostradach'&&C.CTRY_LIM_T.XK==='50 w zabudowie, 80 poza, 130 na autostradach','limity XK');
ok(!C.ALC_C.XK&&!C.WT_C.XK,'bez wiersza o alkoholu i oponach (źródła się różnią)');
ok(Object.keys(C.INS_C).join()==='XK'&&/Zielonej Karty/.test(C.INS_C.XK)&&/ubezpieczenie graniczne/.test(C.INS_C.XK),'ubezpieczenie graniczne: tylko Kosowo');
ok(Object.keys(C.WARN_C).join()==='XK'&&/Serbi/.test(C.WARN_C.XK),'uwaga o wjeździe do Serbii: tylko Kosowo');
ok(Object.keys(C.GC_C).sort().join()==='AL,MK'&&!C.GC_C.XK,'Zielona Karta bez zmian (Albania, Macedonia Północna), Kosowo poza systemem');
ok(C.bdTx('XK')==='Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Potrzebne ubezpieczenie graniczne.','przypomnienie XK: '+JSON.stringify(C.bdTx('XK')));
ok(C.bdTx('RS','XK')==='Limity: 50 w zabudowie, 80 poza, 130 na autostradach. Serbia może nie wpuścić z Kosowa.','przypomnienie Kosowo → Serbia: '+JSON.stringify(C.bdTx('RS','XK')));
for(const f of ['HU',undefined,'MK'])ok(C.bdTx('RS',f)==='Limity: 50 w zabudowie, 80 poza, 130 na autostradach.','przypomnienie '+f+' → Serbia: '+JSON.stringify(C.bdTx('RS',f)));
ok(C.bdTx('XK','RS')===C.bdTx('XK'),'Serbia → Kosowo: bez uwagi o Serbii');
ok(C.bdTx('MK','XK')==='Limity: 50 w zabudowie, 80–90 poza, 130 na autostradach. Potrzebna Zielona Karta.','Kosowo → Macedonia Północna: '+JSON.stringify(C.bdTx('MK','XK')));
for(const d of ['2027-01-15T10:00:00Z','2027-07-15T10:00:00Z']){ok(C.tzTx('XK',new Date(d))==='','czas XK '+d);ok(!C.wtIn('XK',new Date(d)),'opony XK '+d)}
let t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(35+Math.random()*36,-5+Math.random()*36);console.log('ctryAt ×20000:',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<20000;i++)C.ctryAt(41.5+Math.random()*2,19.5+Math.random()*3);console.log('ctryAt ×20000 (Bałkany):',Date.now()-t0,'ms');
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
