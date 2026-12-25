// składnia skryptów strony (bez zewnętrznych): każdy blok <script> bez src kompilowany przez vm.Script (bez uruchamiania)
const fs=require('fs'),vm=require('vm');
const s=fs.readFileSync(process.argv[2],'utf8');
const re=/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g;let m,n=0,bad=0;
while((m=re.exec(s))){n++;try{new vm.Script(m[1],{filename:'skrypt'+n+'.js'})}catch(e){bad++;console.log('skrypt',n,':',String(e).slice(0,300))}}
console.log('skryptów:',n,'błędów:',bad);process.exit(bad?1:0);
