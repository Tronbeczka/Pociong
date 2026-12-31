// Wersja 698: opony zimowe – okresy (wtIn) i kraje z ramki dla tras po prostej (ctryList)
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
const code='const rad=x=>x*Math.PI/180;\n'+grab('function dist(')+'\n'+L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('const WT_C=')+'\n'+grab('function wtIn(')+'\nmodule.exports={ctryList,wtIn,WT_C};';
fs.writeFileSync('/tmp/zima_m.js',code);const V=require('/tmp/zima_m.js');
let bad=0;const ok=(n,c)=>{if(!c){bad++;console.log('BŁĄD',n)}};
const D=(s)=>new Date(s+'T12:00:00');
for(const [k,s,e] of [['CZ','11-01','03-31'],['AT','11-01','04-15'],['DE','11-01','04-15'],['SK','11-01','04-15'],['SI','11-15','03-15'],['LT','11-10','03-31'],
  ['IT','11-15','04-15'],['HR','11-15','04-15'],['RS','11-01','04-01'],['RO','11-01','04-15'],['BG','11-15','03-01']].filter(x=>V.WT_C[x[0]])){   // 703: nowe kraje (gdy są w pliku)
  const [sm,sd]=s.split('-').map(Number),[em,ed]=e.split('-').map(Number);
  const pre=new Date(2026,sm-1,sd-1,12),first=new Date(2026,sm-1,sd,12),last=new Date(2027,em-1,ed,12),post=new Date(2027,em-1,ed+1,12);
  ok(k+' dzień przed',!V.wtIn(k,pre));ok(k+' pierwszy',V.wtIn(k,first));ok(k+' ostatni',V.wtIn(k,last));ok(k+' dzień po',!V.wtIn(k,post));
  ok(k+' 30 XII',V.wtIn(k,D('2026-12-30')));ok(k+' lipiec',!V.wtIn(k,D('2027-07-15')));
  ok(k+' 23:59 ostatniego dnia',V.wtIn(k,new Date(2027,em-1,ed,23,59)));ok(k+' 00:00 dnia po',!V.wtIn(k,new Date(2027,em-1,ed+1,0,0)))}
ok('PL – brak',!V.wtIn('PL',D('2026-12-30')));ok('HU – brak',!V.wtIn('HU',D('2026-12-30')));ok('CH – brak',!V.wtIn('CH',D('2026-12-30')));
ok('zła data',!V.wtIn('CZ',new Date('x')));ok('brak daty',!V.wtIn('CZ',null));
ok('29 II 2028 (CZ)',V.wtIn('CZ',new Date(2028,1,29,12)));
const line=(P)=>{const co=[];for(let i=1;i<P.length;i++){for(let k=0;k<20;k++){const t=k/20;co.push([P[i-1][1]+(P[i][1]-P[i-1][1])*t,P[i-1][0]+(P[i][0]-P[i-1][0])*t])}}co.push([P[P.length-1][1],P[P.length-1][0]]);return {geometry:{coordinates:co}}};
const dz=D('2026-12-30'),dl=D('2027-04-10');
for(const [n,P,exp,expA] of [['Racibórz→Wiedeń',[[50.09,18.22],[48.21,16.37]],'CZ,AT','AT'],['Wrocław→Wenecja (Włochy)',[[51.10,17.03],[45.44,12.33]],V.WT_C.IT?'CZ,AT,IT':'CZ,AT',V.WT_C.IT?'AT,IT':'AT'],
  ['Kraków→Budapeszt',[[50.06,19.94],[47.50,19.04]],'SK','SK'],['Wrocław→Lublana',[[51.10,17.03],[46.06,14.51]],'CZ,AT,SI','AT'],['Szczecin→Berlin',[[53.43,14.55],[52.52,13.40]],'DE','DE'],
  ['Wrocław→Opole',[[51.10,17.03],[50.67,17.93]],'',''],['Innsbruck→Salzburg (prosta przez Bawarię)',[[47.26,11.39],[47.80,13.04]],'AT,DE','AT,DE'],['Innsbruck→Lienz (prosta przez Tyrol Południowy)',[[47.26,11.39],[46.83,12.77]],V.WT_C.IT?'AT,IT':'AT',V.WT_C.IT?'AT,IT':'AT'],['Suwałki→Wilno',[[54.10,22.93],[54.40,23.40],[54.69,25.28]],'LT','']]){
  const c=V.ctryList(line(P)),z=c.L.filter(k=>V.wtIn(k,dz)).join(','),w=c.L.filter(k=>V.wtIn(k,dl)).join(',');
  ok(n+' grudzień: '+z+' (oczekiwane '+exp+')',z===exp);ok(n+' 10 kwietnia: '+w+' (oczekiwane '+expA+')',w===expA);console.log(n.padEnd(36),'kraje',c.L.join('→'),c.unk?'(+nieznane)':'','| grudzień:',z||'–','| 10 IV:',w||'–')}
console.log(bad?'BŁĘDÓW: '+bad:'WSZYSTKO OK');
