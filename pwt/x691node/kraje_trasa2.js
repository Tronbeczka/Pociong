const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
const code='const rad=x=>x*Math.PI/180;\n'+grab('function dist(')+'\n'+L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\nmodule.exports={ctryVia,ctryAt,ctrySure,ctryBd,dist};';
fs.writeFileSync('/tmp/via_m2.js',code);const V=require('/tmp/via_m2.js');
// granica Kudowa–Náchod
let A=[50.443,16.244],B=[50.416,16.163];console.log('A',V.ctryAt(...A),'B',V.ctryAt(...B));
let lo=0,hi=1;for(let k=0;k<40;k++){const m=(lo+hi)/2,p=[A[0]+(B[0]-A[0])*m,A[1]+(B[1]-A[1])*m];if(V.ctryAt(...p)==='PL')lo=m;else hi=m}
const X=[A[0]+(B[0]-A[0])*lo,A[1]+(B[1]-A[1])*lo];console.log('granica',X.map(v=>v.toFixed(5)).join(','),'od A',Math.round(V.dist(A[0],A[1],X[0],X[1])),'m');
// punkt 0,7 km za granicą w kierunku B
const u=[(B[0]-A[0]),(B[1]-A[1])],Lab=V.dist(A[0],A[1],B[0],B[1]),f=700/Lab;const Y=[X[0]+u[0]*f,X[1]+u[1]*f];console.log('Y',Y.map(v=>v.toFixed(5)).join(','),V.ctryAt(...Y));
const W=[50.47,16.30];console.log('W',V.ctryAt(...W),V.ctrySure(...W));
const line=(P)=>{const co=[];for(let i=1;i<P.length;i++){for(let k=0;k<20;k++){const t=k/20;co.push([P[i-1][1]+(P[i][1]-P[i-1][1])*t,P[i-1][0]+(P[i][0]-P[i-1][0])*t])}}co.push([P[P.length-1][1],P[P.length-1][0]]);return {geometry:{coordinates:co}}};
console.log('dip W→A→Y→A→W2',JSON.stringify(V.ctryVia(line([W,A,Y,A,[50.50,16.40]]))));
console.log('A→B',JSON.stringify(V.ctryVia(line([W,A,B]))));
console.log('Racibórz→Wiedeń',JSON.stringify(V.ctryVia(line([[50.09,18.22],[48.21,16.37]]))));
console.log('Wrocław→Opole',JSON.stringify(V.ctryVia(line([[51.10,17.03],[50.67,17.93]]))));
console.log('Wrocław→Wenecja',JSON.stringify(V.ctryVia(line([[51.10,17.03],[45.44,12.33]]))));
console.log('Kraków→Budapeszt',JSON.stringify(V.ctryVia(line([[50.06,19.94],[47.50,19.04]]))));
