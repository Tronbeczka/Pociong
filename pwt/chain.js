// kolejność gałęzi cmd(): pierwsze dopasowanie (bez wykonywania kodu aplikacji)
const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
const i=s.indexOf('async function cmd(txt){'),j=s.indexOf('window.__vcmd=cmd;');
const seg=s.slice(i,j);
// warunki gałęzi: linie zaczynające się od if( / }else if( / else if(
const conds=[];
for(const line of seg.split('\n')){
  const m=line.match(/^    \}?(?:else )?if\((.*)/);if(!m)continue;
  // wytnij warunek do pierwszego '){' na poziomie nawiasów
  let c=m[1],d=1,k=0;for(;k<c.length;k++){if(c[k]==='\\'){k++;continue}if(c[k]==='(')d++;else if(c[k]===')'){d--;if(d===0)break}}
  conds.push(c.slice(0,k));
}
const tests=process.argv.slice(3);
// stany aplikacji w warunkach gałęzi (bez trasy, bez planera); błąd w warunku = brak dopasowania (wypisany)
var window={},route=null,last=null,nav=null,$=()=>({style:{display:'none'}}),getComputedStyle=()=>({display:'none'});
const res=[];
for(const raw of tests){const t=raw.toLowerCase().trim();let m,hit=-1;
  for(let n=0;n<conds.length;n++){let ok=false;try{ok=eval(conds[n].replace(/\(m=t\.match/,'(m=t.match'))}catch(e){ok='ERR '+e.message}
    if(typeof ok==='string'){console.log('  (błąd w warunku',n+':',ok.slice(0,80)+')');ok=false}
    if(ok){hit=n;break}}
  console.log(JSON.stringify(raw).padEnd(42),'→',hit,hit>=0?conds[hit].slice(0,90):'(fallback)');
}
