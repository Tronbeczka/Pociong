const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const grab=(start)=>{const a=L.findIndex(l=>l.startsWith(start));let depth=0,b=a;for(;b<L.length;b++){for(const ch of L[b]){if(ch==='{')depth++;else if(ch==='}')depth--}if(depth===0)break}return L.slice(a,b+1).join('\n')};
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function ctrySure('));
const code=L.slice(a,b+3).join('\n')+'\n'+[grab('function limMw('),grab('function limDefCtry('),grab('function parseMaxL('),grab('function parseMax('),grab('function spEntry('),grab('function buildSP(')].concat(L.some(l=>l.startsWith('function spCond('))?[grab('function spCond(')]:[]).concat(L.some(l=>l.startsWith('function lanesDir('))?[grab('function lanesDir(')]:[]).join('\n')+'\nconst rad=x=>x*Math.PI/180;module.exports={limMw,limDefCtry,spEntry,buildSP};';
fs.writeFileSync('/tmp/nodect/sp694_m.js',code);const S=require('/tmp/nodect/sp694_m.js');
console.log([S.limMw('PL'),S.limMw('CZ'),S.limMw('SK'),S.limMw('AT'),S.limMw('HU'),S.limMw('SI'),S.limMw('CH'),S.limMw('DE'),S.limMw(null,'D1'),S.limMw(null,'A4'),S.limMw(null,'M1;E 60'),S.limMw('LT')].join(','));
console.log(JSON.stringify([S.limDefCtry('PL','pr',false),S.limDefCtry('DE','pr',false),S.limDefCtry('AT','sc',false),S.limDefCtry('CH','tr',false),S.limDefCtry('CZ','pr',false),S.limDefCtry(null,'pr',false),S.limDefCtry('DE','pr',true),S.limDefCtry('DE','rs',false),S.limDefCtry('PL','mw',false),S.limDefCtry(null,'mw',false),S.limDefCtry('DE','mw',false),S.limDefCtry('CZ','mw',false)]));
const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];
const SP=S.buildSP({elements:[{type:'way',id:1,tags:{highway:'motorway',ref:'A9'},geometry:g(48.30,11.60)},{type:'way',id:2,tags:{highway:'motorway',ref:'D1'},geometry:g(49.60,16.40)},
 {type:'way',id:3,tags:{highway:'motorway',ref:'A4'},geometry:g(50.30,18.90)},{type:'way',id:4,tags:{highway:'motorway',ref:'A1',maxspeed:'110'},geometry:g(48.20,15.00)},
 {type:'way',id:5,tags:{highway:'motorway',ref:'A1'},geometry:g(48.20,15.00)},{type:'way',id:6,tags:{highway:'primary',ref:'B2'},geometry:g(48.30,11.60)}]},50,15);
console.log(JSON.stringify(SP.map(e=>e.v)));
