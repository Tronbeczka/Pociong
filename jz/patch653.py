# Wersja 653: planer – dotknięcie napisu „Cel: otwarte do …” pokazuje godziny celu w całym tygodniu, z zaznaczonym dniem i godziną przyjazdu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 652 ===== */\n",
    "/* ===== END Wersja 652 ===== */\n"
    "/* ===== Wersja 653: planer – godziny celu w całym tygodniu (dotknięcie napisu), dzień przyjazdu zaznaczony ===== */\n"
    "#pick #ohinfo[role=button]{cursor:pointer;border-radius:8px;-webkit-tap-highlight-color:transparent}\n"
    "#pick #ohinfo[role=button]:active{opacity:.75}\n"
    "#pick #ohinfo .ic.ch{width:15px;height:15px;margin:2px 0 0 auto;opacity:.7}\n"
    "#dlg .ohwk li .tg.ar,#dlg .ohwk li.t .tg.ar{background:#1558b0;color:#fff}\n"
    "body.night #dlg .ohwk li .tg.ar,body.night #dlg .ohwk li.t .tg.ar{background:#6aa9ff;color:#0b1220}\n"
    "#dlg .ohwk li.ar:not(.t){box-shadow:inset 3px 0 0 #1558b0}\n"
    "body.night #dlg .ohwk li.ar:not(.t){box-shadow:inset 3px 0 0 #6aa9ff}\n"
    "/* ===== END Wersja 653 ===== */\n")
# ohWeek – dzień przyjazdu
rep("function ohWeek(s,ms){   // null – nie da się odczytać;",
    "function ohWeek(s,ms,ar){   // 653: ar – chwila przyjazdu (ten dzień z dopiskiem „przyjazd ok. 20:08”); null – nie da się odczytać;")
rep("    L.push({n:n[0].toUpperCase()+n.slice(1),dt,tg:[k===0?'dziś':k===1?'jutro':'',hol?'święto':''].filter(Boolean),h,off,nt,k});",
    "    const tg=[k===0?'dziś':k===1?'jutro':'',hol?'święto':''].filter(Boolean);let a=0;\n"
    "    if(ar!=null&&isFinite(ar)){const q=new Date(Math.round(ar/60000)*60000);if(q.getFullYear()===d.getFullYear()&&q.getMonth()===d.getMonth()&&q.getDate()===d.getDate()){tg.push('przyjazd ok. '+hmR(ar));a=1}}   // dzień zgodny z wyświetlaną (zaokrągloną) godziną\n"
    "    L.push({n:n[0].toUpperCase()+n.slice(1),dt,tg,h,off,nt,k,ar:a});")
rep("function ohWeekDlg(s,it){\n  const W=ohWeek(s,nowT()*1000);if(!W)return;",
    "function ohWeekDlg(s,it,ar){\n  const W=ohWeek(s,nowT()*1000,ar);if(!W)return;")
# ohDest – napis jako przycisk
rep("  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';\n  const pt=F.to&&F.to.pt;",
    "  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';\n"
    "  ['role','tabindex','aria-haspopup','title'].forEach(a=>el.removeAttribute(a));el.onclick=el.onkeydown=null;   // 653\n"
    "  const pt=F.to&&F.to.pt;")
rep("    const x=document.createElement('span');x.textContent='Cel: '+t+' (godziny z OpenStreetMap)';el.append(x);\n",
    "    const x=document.createElement('span');x.textContent='Cel: '+t+' (godziny z OpenStreetMap)';el.append(x);\n"
    "    {   // Wersja 653: dotknięcie – godziny w całym tygodniu (dzień przyjazdu zaznaczony)\n"
    "      el.insertAdjacentHTML('beforeend',icoSvg('chev','ch'));el.setAttribute('role','button');el.tabIndex=0;el.setAttribute('aria-haspopup','dialog');el.title='Godziny otwarcia celu w całym tygodniu';\n"
    "      el.onclick=()=>{try{ohWeekDlg(s,{title:String(pt.label||'').split(',')[0]},arr)}catch(e){}};\n"
    "      el.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();el.click()}}}\n")
rep('<span id="ver">wersja 652<','<span id="ver">wersja 653<')
open(dst,'w').write(s);print('zapisano',dst)
