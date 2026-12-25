const fs=require('fs');const s=fs.readFileSync(process.argv[2],'utf8');
const i=s.indexOf("if(/(być|byc|wyjazd|wyjeżdż",s.indexOf("Wersja 550: godziny słowami")),j=s.indexOf("if(o.join(' ')!==t){t=o.join(' ');raw=oR.join(' ')}}",i);
const blk=s.slice(i,j)+"if(o.join(' ')!==t){t=o.join(' ');raw=oR.join(' ')}}";
const f=new Function('t','raw',blk+';return [t,raw]');
for(const p of process.argv.slice(3)){let raw=p.replace(/[.,!?;:…"„”«»“()\[\]]+/g,' ').replace(/\s+/g,' ').trim(),t=raw.toLowerCase();const [a,b]=f(t,raw);console.log(JSON.stringify(p).padEnd(48),'→',JSON.stringify(a),a!==b.toLowerCase()?'  RAW:'+b:'')}
