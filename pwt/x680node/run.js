const fs=require('fs');
const [,,app]=process.argv;
const L=fs.readFileSync(app,'utf8').split('\n');
const a=L.findIndex(l=>l.startsWith('const OH_WD=')),b=L.findIndex(l=>l.startsWith('const OHC=new Map()'));
const code=L.slice(a,b).join('\n')+'\nmodule.exports={ohParse,ohState,ohTxt,ohDay,plHol};';
fs.writeFileSync(process.env.OHJS||'/tmp/nodeoh/oh.js',code);
const O=require(process.env.OHJS||'/tmp/nodeoh/oh.js');
const CASES=JSON.parse(fs.readFileSync(process.env.CASES||'/tmp/nodeoh/cases.json','utf8'));
let bad=0;
for(const [s,t,e] of CASES){const ms=new Date(t).getTime();let x;try{x=O.ohTxt(O.ohState(O.ohParse(s),ms),ms).replace(/\u00a0/g,' ')}catch(er){x='ERR '+er}
  if(x!==e){bad++;console.log('ZLE',JSON.stringify([s,t,x,e]))}}
console.log('przypadków',CASES.length,'złych',bad);
