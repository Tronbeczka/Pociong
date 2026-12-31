const fs=require('fs');const L=fs.readFileSync(process.argv[2],'utf8').split('\n');
const a=L.findIndex(l=>l.startsWith('const CTRY_D=')),b=L.findIndex(l=>l.startsWith('function vigOf('));
const code=L.slice(a,b).join('\n')+'\nmodule.exports={ctryAt,ctryBd,ctrySure,ctryLoad,CTRY_NM,CTRY_GEN};';
fs.writeFileSync('/tmp/nodect/ct.js',code);const C=require('/tmp/nodect/ct.js');
const T=[['Görlitz DE',51.1466,14.9766,'DE'],['Zgorzelec PL',51.1520,15.0164,'PL'],['Frankfurt/O DE',52.3416,14.5507,'DE'],['Słubice PL',52.3500,14.5650,'PL'],
 ['Cieszyn PL',49.7490,18.6320,'PL'],['Gorzyczki PL',49.9306,18.3929,'PL'],['Věřňovice CZ',49.9160,18.3720,'CZ'],['Chyżne PL',49.4170,19.6670,'PL'],['Trstená SK',49.3610,19.6130,'SK'],
 ['Kudowa PL',50.4430,16.2440,'PL'],['Náchod CZ',50.4160,16.1630,'CZ'],['Kalvarija LT',54.4140,23.2280,'LT'],['Kaliningrad RU',54.7100,20.5100,null],['Salzburg AT',47.8000,13.0400,'AT'],
 ['Kufstein AT',47.5830,12.1700,'AT'],['Gries/Brenner AT',47.0400,11.4800,'AT'],['Vipiteno IT',46.8970,11.4300,null],['Bratislava SK',48.1480,17.1070,'SK'],['Hainburg AT',48.1460,16.9420,'AT'],
 ['Mosonmagyaróvár HU',47.8700,17.2700,'HU'],['Šentilj SI',46.6800,15.6500,'SI'],['Rosenbach AT',46.5800,14.0300,'AT'],['Hrušica SI',46.4700,14.0200,'SI'],['Basel CH',47.5600,7.5900,'CH'],
 ['Wrocław PL',51.1079,17.0385,'PL'],['Warszawa PL',52.2297,21.0122,'PL'],['Kraków PL',50.0647,19.9450,'PL'],['Gdańsk PL',54.3520,18.6466,'PL'],['Praga CZ',50.0755,14.4378,'CZ'],
 ['Wiedeń AT',48.2082,16.3738,'AT'],['Budapeszt HU',47.4979,19.0402,'HU'],['Berlin DE',52.52,13.405,'DE'],['Lublana SI',46.0569,14.5058,'SI'],['Zurych CH',47.3769,8.5417,'CH'],
 ['Wilno LT',54.6872,25.2797,'LT'],['Lwów UA',49.84,24.03,null],['Brześć BY',52.097,23.734,null],['Zagrzeb HR',45.815,15.9819,null],['Morze Bałtyckie',55.0,17.0,null],
 ['Szpindlerowy Młyn CZ',50.7260,15.6090,'CZ'],['Zakopane PL',49.2992,19.9496,'PL'],['Szczyrbskie Jezioro SK',49.1180,20.0560,'SK']];
{const m=fs.readFileSync(process.argv[2],'utf8').match(/id="ver">wersja (\d+)</);if(m&&+m[1]>=703)for(const x of T){if(x[0]==='Vipiteno IT')x[3]='IT';if(x[0]==='Zagrzeb HR')x[3]='HR'}}   // od 703: Włochy i Chorwacja w obrysach
let bad=0;for(const [n,la,lo,e] of T){const k=C.ctryAt(la,lo);if(k!==e){bad++;console.log('ZŁE',n,k,e)}}
console.log('punktów',T.length,'złych',bad);
console.log('bd Wrocław',Math.round(C.ctryBd(51.1079,17.0385)),'bd Gorzyczki',Math.round(C.ctryBd(49.9306,18.3929)),'sure Gorzyczki',C.ctrySure(49.9306,18.3929),'sure Praga',C.ctrySure(50.0755,14.4378));
let t0=Date.now();let n=0;for(let i=0;i<20000;i++){C.ctryAt(49+Math.random()*6,14+Math.random()*10);n++}console.log('ctryAt ×20000:',Date.now()-t0,'ms');
t0=Date.now();for(let i=0;i<2000;i++){C.ctryBd(49+Math.random()*6,14+Math.random()*10)}console.log('ctryBd ×2000:',Date.now()-t0,'ms');
