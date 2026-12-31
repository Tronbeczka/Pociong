global.dist=(a,b,c,d)=>{const R=6371000,r=x=>x*Math.PI/180,dl=r(c-a),dn=r(d-b);const x=Math.sin(dl/2)**2+Math.cos(r(a))*Math.cos(r(c))*Math.sin(dn/2)**2;return 2*R*Math.asin(Math.sqrt(x))};
global.fmtMin=function(m){m=Math.max(0,Math.round(+m||0));return m<60?m+' min':Math.floor(m/60)+' h'+(m%60?' '+(m%60)+' min':'')};
const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));if(a<0)throw new Error('brak '+start);let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
fs.writeFileSync('/tmp/nodect/prom_m.js',L.slice(a,b).join('\n')+'\n'+grab('function ctryList(')+'\n'+grab('function ferOf(')+'\n'+grab('function ferTx(')+'\n'+grab('function ctryVia(')+'\nmodule.exports={ctryList,ctryVia,ferOf,ferTx};');
const C=require('/tmp/nodect/prom_m.js');
const seg=(P,k=20)=>{const R=[];for(let i=1;i<P.length;i++)for(let j=0;j<k;j++)R.push([P[i-1][0]+(P[i][0]-P[i-1][0])*j/k,P[i-1][1]+(P[i][1]-P[i-1][1])*j/k]);R.push(P[P.length-1]);return R};
const Ls=R=>{let s=0;for(let i=1;i<R.length;i++)s+=dist(R[i-1][0],R[i-1][1],R[i][0],R[i][1]);return s};
const A=[[54.352,18.646],[54.42,18.60],[54.533,18.560]],FR=[[54.533,18.560],[54.60,18.85],[55.00,18.60],[55.50,17.50],[55.95,16.30],[56.104,15.655]],B=[[56.104,15.655],[56.161,15.587],[56.40,15.95],[56.663,16.356]];
const ra=seg(A),rf=seg(FR),rb=seg(B),R=ra.concat(rf.slice(1),rb.slice(1));
const mk=(fe)=>({geometry:{coordinates:R.map(p=>[p[1],p[0]])},steps:[{type:'depart',dist:Ls(ra),dur:100},fe?{type:'ferry',fe:1,dist:Ls(rf),dur:37800}:{type:'notification',dist:Ls(rf),dur:37800},{type:fe?'ferry_out':'notification',dist:Ls(rb),dur:3000},{type:'arrive',dist:0,dur:0}]});
const r1=mk(true),r0=mk(false);
console.log('z promem:',JSON.stringify(C.ctryVia(r1)),JSON.stringify(C.ctryList(r1)),C.ferTx(r1),JSON.stringify(C.ferOf(r1)));
console.log('bez oznaczenia promu:',JSON.stringify(C.ctryVia(r0)),JSON.stringify(C.ctryList(r0)),JSON.stringify(C.ferTx(r0)));
// prom do kraju spoza obsługiwanych: Gdańsk -> Kaliningrad lądem (nie prom) – nadal nieznany
const K=seg([[54.352,18.646],[54.40,19.50],[54.71,20.51]]);const rk={geometry:{coordinates:K.map(p=>[p[1],p[0]])},steps:[{type:'depart',dist:Ls(K),dur:1},{type:'arrive',dist:0,dur:0}]};
console.log('Gdańsk → Królewiec (ląd):',JSON.stringify(C.ctryList(rk)));
