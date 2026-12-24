// pierwsza gałąź dla listy fraz w dwóch wersjach – porównanie (źródło warunku)
const fs=require('fs');
function conds(file){const s=fs.readFileSync(file,'utf8');const i=s.indexOf('async function cmd(txt){'),j=s.indexOf('window.__vcmd=cmd;');const seg=s.slice(i,j);const C=[];
  for(const line of seg.split('\n')){const m=line.match(/^    \}?(?:else )?if\((.*)/);if(!m)continue;let c=m[1],d=1,k=0;for(;k<c.length;k++){if(c[k]==='\\'){k++;continue}if(c[k]==='(')d++;else if(c[k]===')'){d--;if(d===0)break}}C.push(c.slice(0,k))}return C}
const A=conds(process.argv[2]),B=conds(process.argv[3]),P=JSON.parse(fs.readFileSync(process.argv[4],'utf8'));
var window={},route=null,last=null,nav=null,$=()=>({style:{display:'none'}}),getComputedStyle=()=>({display:'none'}),places={home:null,work:null,recent:[]},favMatch=()=>null;
function hit(C,raw){let t=raw.toLowerCase().replace(/[.,!?;:…"„”«»“()\[\]]+/g,' ').replace(/\s+/g,' ').trim(),m;
  if(/^(?:ostatni|poprzedni)\S*\s+(?:cel|celu|miejsce|adres)$/.test(t)&&C===B)t='jedź do '+t;
  for(let n=0;n<C.length;n++){let ok=false;try{ok=eval(C[n])}catch(e){ok=false}if(ok)return C[n].slice(0,70)}return '(fallback)'}
let ch=0;for(const p of P){const a=hit(A,p),b=hit(B,p);if(a!==b){ch++;console.log(JSON.stringify(p).padEnd(40),'\n   stara:',a,'\n   nowa :',b)}}
console.log('zmienionych:',ch,'z',P.length);
