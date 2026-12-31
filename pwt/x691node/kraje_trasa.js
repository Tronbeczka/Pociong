const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
const dl=grab('function dist(');
const code='const rad=x=>x*Math.PI/180;\n'+dl+'\n'+L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+(L.some(l=>l.startsWith('function ferOf('))?'\n'+grab('function ferOf('):'')+'\n'+grab('function ctryVia(')+'\nmodule.exports={ctryVia};';
fs.writeFileSync('/tmp/via_m.js',code);const V=require('/tmp/via_m.js');
const R=(A,B)=>{const co=[];for(let k=0;k<=200;k++)co.push([A[1]+(B[1]-A[1])*k/200,A[0]+(B[0]-A[0])*k/200]);return {geometry:{coordinates:co}}};
for(const [n,A,B] of [['Wrocław→Praga',[51.10,17.03],[50.08,14.44]],['Wrocław→Wiedeń',[51.10,17.03],[48.21,16.37]],['Kraków→Budapeszt',[50.06,19.94],[47.50,19.04]],
  ['Kudowa→Náchod',[50.443,16.244],[50.416,16.163]],['Wrocław→Kraków',[51.10,17.03],[50.06,19.94]],['Görlitz→Zgorzelec',[51.1466,14.9766],[51.1520,15.0164]],['Warszawa→Wilno',[52.23,21.01],[54.69,25.28]],
  ['Szczecin→Berlin',[53.43,14.55],[52.52,13.40]],['Wrocław→Lublana',[51.10,17.03],[46.06,14.51]]])console.log(n,JSON.stringify(V.ctryVia(R(A,B))));
