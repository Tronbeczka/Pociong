# Wersja 652: podgląd miejsca – dotknięcie napisu z godzinami otwarcia pokazuje godziny na cały tydzień (od dziś, ze świętami) – czytelna lista dni
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# pigułka – przycisk
rep('<div id="brwOh" role="status" style="display:none"></div>',
    '<button id="brwOh" type="button" aria-live="polite" aria-haspopup="dialog" style="display:none"></button>')
# okno pytania – miejsce na dodatkową treść (element)
rep('<p id="dlgP"></p><input id="dlgIn"','<p id="dlgP"></p><div id="dlgX"></div><input id="dlgIn"')
rep("$('dlgP').style.whiteSpace=o.left?'pre-line':'';",
    "$('dlgP').style.whiteSpace=o.left?'pre-line':'';{const X=$('dlgX');if(X){X.textContent='';if(o.node)X.append(o.node)}}   /* 652: o.node – dodatkowa treść (np. lista dni) */")
rep("/* ===== END Wersja 643 ===== */\n",
    "/* ===== END Wersja 643 ===== */\n"
    "/* ===== Wersja 652: godziny otwarcia na cały tydzień – pigułka w podglądzie miejsca to przycisk; w oknie lista dni ===== */\n"
    "#brwOh{pointer-events:auto;cursor:pointer;border:0;font-family:inherit;-webkit-tap-highlight-color:transparent}\n"
    "#brwOh .ic.ch{width:14px;height:14px;margin:0 -5px 0 -2px;opacity:.7}\n"
    "#brwOh:active{filter:brightness(.93)}\n"
    "#dlgX:empty{display:none}\n"
    "#dlg .ohwk{list-style:none;margin:0;padding:0;text-align:left;font-size:.95rem;line-height:1.35}\n"
    "#dlg .ohwk li{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:8px 10px;margin:0 -10px;border-top:1px solid var(--u-hair)}\n"
    "#dlg .ohwk li:first-child,#dlg .ohwk li.t,#dlg .ohwk li.t+li{border-top-color:transparent}\n"
    "#dlg .ohwk li.t{background:var(--u-accSoft);border-radius:12px}\n"
    "#dlg .ohwk .d{min-width:0;color:var(--u-ink)}\n"
    "#dlg .ohwk .d b{display:inline;font-size:inherit;font-weight:600;line-height:inherit;margin:0}\n"
    "#dlg .ohwk li.t .d b{font-weight:800}\n"
    "#dlg .ohwk .tg{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:999px;background:var(--u-surf2);color:var(--u-ink2);font-size:.72rem;font-weight:700;line-height:1.4;vertical-align:1px;white-space:nowrap}\n"
    "#dlg .ohwk li.t .tg{background:var(--u-surf)}\n"
    "#dlg .ohwk .h{flex:none;text-align:right;font-variant-numeric:tabular-nums;color:var(--u-ink);font-weight:600}\n"
    "#dlg .ohwk .h span{display:block;white-space:nowrap}\n"
    "#dlg .ohwk li.off .h{color:#b3261e}\n"
    "body.night #dlg .ohwk li.off .h{color:#ff8f80}\n"
    "#dlg .ohwk .nt{display:block;max-width:150px;margin-top:1px;font-size:.76rem;font-weight:500;line-height:1.3;color:var(--u-ink2);white-space:normal}\n"
    "#dlg p.ohall{margin:0;font-weight:700;color:var(--u-ink)}\n"
    "#dlg p.src{margin:12px 0 14px;font-size:.8rem;line-height:1.35}\n"
    "@media (max-height:420px){#dlg .ohwk{font-size:.9rem}#dlg .ohwk li{padding:5px 10px}#dlg p.src{margin:8px 0 10px}}   /* poziomo – więcej dni na raz */\n"
    "/* ===== END Wersja 652 ===== */\n")
# ohDay – osobno niepewność z samych reguł (bez dopisku o święcie)
rep("  if(hol&&!P.ph)unk=true;\n  return {iv,unk};",
    "  const ru=unk;if(hol&&!P.ph)unk=true;   // 652: ru – niepewne z samych reguł (komentarz, „unknown”), nie z powodu święta\n  return {iv,unk,ru};")
# ohPlace – onclick i strzałka
rep("  const e=$('brwOh');if(!e)return;e.style.display='none';e.textContent='';clearInterval(ohPlace.tm);ohPlace.upd=null;",
    "  const e=$('brwOh');if(!e)return;e.style.display='none';e.textContent='';e.onclick=null;clearInterval(ohPlace.tm);ohPlace.upd=null;")
rep("      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.title='Godziny otwarcia z OpenStreetMap';",
    "      e.className=c;e.innerHTML=icoSvg('clock');e.append(T);e.insertAdjacentHTML('beforeend',icoSvg('chev','ch'));e.title='Godziny otwarcia z OpenStreetMap – dotknij, aby zobaczyć cały tydzień';\n"
    "      e.onclick=()=>{try{ohWeekDlg(s,it)}catch(x){}};   // Wersja 652: cały tydzień")
rep("const q3=$('brwOh');if(q3)q3.style.display='none';","const q3=$('brwOh');if(q3){q3.style.display='none';q3.onclick=null}")   # po wyjściu z podglądu – bez obsługi dotknięcia
# funkcje tygodnia – przed ohPlace
rep("// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----\n",
r"""// ---- Wersja 652: godziny otwarcia na cały tydzień (od dziś) – po dotknięciu napisu z godzinami ----
const OH_DAYN=['niedziela','poniedziałek','wtorek','środa','czwartek','piątek','sobota'];
function ohHHMM(m){m=m>1440?m-1440:m;return String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0')}   // 1440 – „24:00”, po północy – godzina następnego dnia
function ohWeek(s,ms){   // null – nie da się odczytać; {all:1} – całą dobę; {L:[{n: „Piątek”, dt: data święta („1 stycznia”), tg: [„dziś”, „święto”], h: [„08:00–12:00”, „13:00–17:00”] albo [„zamknięte”], off, nt: dopisek, k}]} – 7 dni od dnia ms
  const P=ohP(s);if(!P)return null;
  if(P.all)return {all:1};
  const t=new Date(ms),L=[];
  for(let k=0;k<7;k++){
    const d=new Date(t.getFullYear(),t.getMonth(),t.getDate()+k),x=ohDay(P,d.getFullYear(),d.getMonth(),d.getDate()),
      hol=plHol(d.getFullYear()).has((d.getMonth()+1)*100+d.getDate()),G=[];
    for(const v of x.iv.slice().sort((a,b)=>a[0]-b[0])){const g=G[G.length-1];if(g&&v[0]<=g[1])g[1]=Math.max(g[1],v[1]);else G.push(v.slice())}   // reguły dodawane („,”) – przedziały scalone
    const full=G.length===1&&G[0][0]<=0&&G[0][1]>=1440;
    let h=!G.length?['zamknięte']:full?['całą dobę']:G.map(([a,b])=>ohHHMM(a)+'–'+ohHHMM(b)),off=!G.length,nt='';
    if(x.ru){if(full)h=['brak danych'];else nt='niepewne'}   // komentarz albo „unknown” w OSM
    else if(x.unk&&G.length)nt='w święto może być inaczej';   // święto bez osobnej reguły (PH)
    let dt='';if(hol)try{dt=d.toLocaleDateString('pl-PL',{day:'numeric',month:'long'})}catch(e){}
    const n=OH_DAYN[d.getDay()];
    L.push({n:n[0].toUpperCase()+n.slice(1),dt,tg:[k===0?'dziś':k===1?'jutro':'',hol?'święto':''].filter(Boolean),h,off,nt,k});
  }
  return {L};
}
function ohWeekEl(W){   // lista dni do okna: „Poniedziałek [dziś] … 08:00–20:00”
  const u=document.createElement('ul');u.className='ohwk';
  for(const r of W.L){
    const li=document.createElement('li');li.className=(r.k===0?'t':'')+(r.off?' off':'')+(r.ar?' ar':'');
    const d=document.createElement('span'),b=document.createElement('b'),h=document.createElement('span');d.className='d';h.className='h';
    b.textContent=r.n+(r.dt?', '+r.dt:'');d.append(b);
    for(const g of r.tg){const x=document.createElement('small');x.className='tg'+(/^przyjazd/.test(g)?' ar':'');x.textContent=g;d.append(' ',x)}
    for(const v of r.h){const x=document.createElement('span');x.textContent=v;h.append(x)}
    if(r.nt){const x=document.createElement('small');x.className='nt';x.textContent=r.nt;h.append(x)}
    li.append(d,' ',h);u.append(li);
  }
  return u;
}
function ohWeekDlg(s,it){
  const W=ohWeek(s,nowT()*1000);if(!W)return;
  const nm=it&&typeof it.title==='string'?it.title.trim():'',box=document.createElement('div');
  if(W.all){const p=document.createElement('p');p.className='ohall';p.textContent='Otwarte całą dobę, 7 dni w tygodniu.';box.append(p)}
  else box.append(ohWeekEl(W));
  const q=document.createElement('p');q.className='src';q.textContent='Godziny z OpenStreetMap – mogą być nieaktualne.';box.append(q);
  dlg({ic:'clock',title:'Godziny otwarcia',text:nm,node:box,no:false,ok:'Zamknij'});
}
// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----
""")
rep('<span id="ver">wersja 651<','<span id="ver">wersja 652<')
open(dst,'w').write(s);print('zapisano',dst)
