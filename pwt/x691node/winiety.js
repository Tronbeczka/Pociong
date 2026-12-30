const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigRef('));
const dl=L.find(l=>l.startsWith('function dist(')),rl=L.find(l=>/^(const rad=|function rad\()/.test(l));
let dsrc=dl;{const i=L.indexOf(dl);let j=i;while(!/^}/.test(L[j])&&j<i+5&&!dl.trim().endsWith('}'))j++;dsrc=L.slice(i,j+1).join('\n')}
const code=(rl||'')+'\n'+dsrc+'\n'+L.slice(a,b).join('\n')+'\nmodule.exports={vigOf,stepAtFn,ctryAt,ctrySure};';
fs.writeFileSync('/tmp/nodect/vig_m.js',code);const V=require('/tmp/nodect/vig_m.js');
function route(A,B,steps){const n=40,co=[];for(let k=0;k<=n;k++)co.push([A[1]+(B[1]-A[1])*k/n,A[0]+(B[0]-A[0])*k/n]);
  let d=0;for(let i=1;i<co.length;i++){const dy=(co[i][1]-co[i-1][1])*111195,dx=(co[i][0]-co[i-1][0])*111195*Math.cos(co[i][1]*Math.PI/180);d+=Math.hypot(dx,dy)}
  const st=[{dist:0,tl:0,ref:''}].concat(steps.map(([ref,tl])=>({dist:d/steps.length,tl:tl?1:0,ref})),[{dist:0,tl:0,ref:''}]);
  return {geometry:{coordinates:co},steps:st}}
const C=[
 ['Austria A1 Linz–Wiedeń',[48.30,14.30],[48.20,16.20],[['A1',1]],{at:['A1']}],
 ['Austria A1 bez opłaty (toll=no)',[48.30,14.30],[48.20,16.20],[['A1',0]],null],
 ['Polska A4 płatna',[50.25,18.90],[50.06,19.90],[['A4',1]],null],
 ['Słowenia A1 Lublana',[46.05,14.20],[46.00,14.80],[['A1',1]],{si:['A1']}],
 ['Szwajcaria A1 Zurych–Berno',[47.38,8.50],[46.95,7.45],[['A1',1]],{ch:['A1']}],
 ['Niemcy A8 (bez opłat)',[48.10,11.60],[47.85,12.60],[['A8',0]],null],
 ['Włochy A22 płatna (Bolzano)',[46.90,11.43],[46.50,11.35],[['A22',1]],null],
 ['Czechy D1 + Austria A5',[49.30,16.60],[48.30,16.40],[['D1',1],['A5',1]],{cs:['D1'],at:['A5']}],
 ['Austria S6',[47.40,15.10],[47.60,16.00],[['S6',1]],{at:['S6']}],
 ['Słowenia H4',[45.90,13.70],[45.85,14.00],[['H4',1]],{si:['H4']}],
];
let bad=0;for(const [nm,A,B,st,exp] of C){const v=V.vigOf(route(A,B,st));
  const got=v?Object.fromEntries(['cs','hu','at','si','ch'].filter(k=>v[k]&&v[k].length).map(k=>[k,v[k]])):null;
  const ok=JSON.stringify(got)===JSON.stringify(exp);if(!ok)bad++;console.log(ok?'ok ':'ZŁE',nm,JSON.stringify(got),v?('km '+v.km.toFixed(1)):'')}
console.log('złych',bad);
