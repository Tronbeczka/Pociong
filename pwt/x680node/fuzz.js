const O=require(process.env.OHJS||'/tmp/nodeoh/oh.js');
const tok=['Mo','Tu','We','Th','Fr','Sa','Su','PH','Jan','Feb','Dec','-','–',',',';',':',' ','[1]','[-1]','[1,3]','[1-2]','[6]','[','] ','08:00','16:00','24:00','00:00','12:30','off','open','"x"','1','24','31','+','24/7','unknown'];
let n=0,parsed=0,err=0;const t0=Date.now();
const r=()=>tok[Math.floor(Math.random()*tok.length)];
for(let i=0;i<200000;i++){let s='';const k=1+Math.floor(Math.random()*12);for(let j=0;j<k;j++)s+=r();
  let P;try{P=O.ohParse(s)}catch(e){err++;console.log('THROW parse',JSON.stringify(s),e.message);if(err>5)break;continue}
  if(P){parsed++;const ms=new Date(2027,0,1+Math.floor(Math.random()*60),Math.floor(Math.random()*24)).getTime();
    try{const st=O.ohState(P,ms);O.ohTxt(st,ms)}catch(e){err++;console.log('THROW state',JSON.stringify(s),e.message);if(err>5)break}}
  n++}
console.log('n',n,'parsed',parsed,'err',err,'ms',Date.now()-t0);
