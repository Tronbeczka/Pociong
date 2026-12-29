# Wersja 665: planer – paliwo (energia) na trasę i koszt: „⛽ Zasięg ok. 600 km · do celu 120 km · na trasę ok. 9,0 l (ok. 56 zł)”;
# cena paliwa (zł/l) albo energii (zł/kWh) w „Więcej opcji → Paliwo”; bez pojemności baku – sam zapis „na trasę …”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<div class="fld"><span>L</span><input id="fuelCons" type="number" inputmode="decimal" min="0" placeholder="Spalanie (l/100 km), np. 7,5"></div>',
    '<div class="fld"><span>L</span><input id="fuelCons" type="number" inputmode="decimal" min="0" placeholder="Spalanie (l/100 km), np. 7,5"></div>'
    '<div class="fld"><span>zł</span><input id="fuelPrice" type="number" inputmode="decimal" min="0" step="0.01" placeholder="Cena paliwa (zł/l), np. 6,20" aria-label="Cena paliwa w złotych za litr"></div>')
rep("function fuelUI(){$('fuelCap').value=fuel.cap||'';$('fuelCons').value=fuel.cons||'';$('fuelLvl').value=fuel.cap&&fuel.cons?Math.round(fuel.lvl):''}",
    "function fuelUI(){$('fuelCap').value=fuel.cap||'';$('fuelCons').value=fuel.cons||'';$('fuelLvl').value=fuel.cap&&fuel.cons?Math.round(fuel.lvl):'';$('fuelPrice').value=fuel.price||''}   // 665: cena")
rep("['fuelCap','fuelCons','fuelLvl'].forEach(id=>$(id).onchange=()=>{",
    "['fuelCap','fuelCons','fuelLvl','fuelPrice'].forEach(id=>$(id).onchange=()=>{")
rep("  fuel.cap=n('fuelCap');fuel.cons=n('fuelCons');if($('fuelLvl').value!=='')fuel.lvl=Math.min(100,n('fuelLvl'));",
    "  fuel.cap=n('fuelCap');fuel.cons=n('fuelCons');if($('fuelLvl').value!=='')fuel.lvl=Math.min(100,n('fuelLvl'));fuel.price=Math.min(50,n('fuelPrice'));   // 665: cena (zł za litr / kWh)")
rep("function fuelPlan(){\n  const el=$('fuelInfo'),a=fuelAdvice();if(!el)return;\n  if(!a){el.textContent='';el.className='';return}\n  const ev=!!fuel.ev;let t=(ev?'🔋':'⛽')+' Zasięg ok. '+Math.round(a.range)+' km'+(a.rem!=null?' · do celu '+a.rem.toFixed(0)+' km':'');\n",
    "// ---- Wersja 665: paliwo (energia) na resztę trasy i jego koszt ----\n"
    "function fuelNeed(){   // {q – litry albo kWh, zl – koszt albo null}; null – brak spalania albo trasy\n"
    "  if(!(fuel.cons>0)||!route||!isFinite(route.len))return null;\n"
    "  const q=Math.max(0,route.len-(route.along||0))/1000*fuel.cons/100;if(!(q>0))return null;\n"
    "  return {q,zl:fuel.price>0?q*fuel.price:null};\n"
    "}\n"
    "function fuelNeedTxt(n){if(!n)return '';const f=x=>x<10?x.toFixed(1).replace('.',','):String(Math.round(x));return 'na trasę ok. '+f(n.q)+(fuel.ev?' kWh':' l')+(n.zl!=null?' (ok. '+f(n.zl)+' zł)':'')}\n"
    "function fuelPlan(){\n  const el=$('fuelInfo'),a=fuelAdvice();if(!el)return;\n"
    "  const nd=fuelNeedTxt(fuelNeed());   // 665\n"
    "  if(!a){el.textContent=nd?(fuel.ev?'🔋 ':'⛽ ')+nd[0].toUpperCase()+nd.slice(1):'';el.className='';return}\n"
    "  const ev=!!fuel.ev;let t=(ev?'🔋':'⛽')+' Zasięg ok. '+Math.round(a.range)+' km'+(a.rem!=null?' · do celu '+a.rem.toFixed(0)+' km':'')+(nd?' · '+nd:'');\n")
rep("  $('fuelCons').placeholder=ev?'Zużycie (kWh/100 km), np. 18':'Spalanie (l/100 km), np. 7,5';",
    "  $('fuelCons').placeholder=ev?'Zużycie (kWh/100 km), np. 18':'Spalanie (l/100 km), np. 7,5';\n"
    "  $('fuelPrice').placeholder=ev?'Cena energii (zł/kWh), np. 1,20':'Cena paliwa (zł/l), np. 6,20';$('fuelPrice').setAttribute('aria-label',ev?'Cena energii w złotych za kWh':'Cena paliwa w złotych za litr');   // 665")
rep('<span id="ver">wersja 664<','<span id="ver">wersja 665<')
open(dst,'w').write(s);print('zapisano',dst)
