# Wersja 256: linia „Potem” jak w Mapach Google i Apple – mała ikona następnego manewru i tablice numerów dróg, „Zaraz potem:” (bursztynowe), gdy następny
# manewr jest tuż za obecnym (do 150 m); z przystankiem po drodze dolny pasek podaje godzinę przyjazdu na przystanek i do celu.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 256: linia „Potem” z ikoną następnego manewru ===== */
#sub .thI{display:inline-block;width:1.15em;height:1.15em;vertical-align:-.22em;margin:0 .3em 0 .04em}
#sub .rsh{font-size:.8em;vertical-align:.05em}
#sub.soon .thL{color:#f5b31c}
/* ===== END Wersja 256 ===== */
"""
rep("""/* ===== END Wersja 254 ===== */
</style>""","""/* ===== END Wersja 254 ===== */
"""+css+"""</style>""")
rep("""  $('sub').textContent=sub;
  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;if(nav.vb!=null)bigNav(nav);else bigSet(nav.txt,true);$('sub').textContent=nav.then||(navSub!=null?nbsp(navSub):sub);""",
"""  $('sub').textContent=sub;$('sub').classList.remove('soon');
  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;if(nav.vb!=null)bigNav(nav);else bigSet(nav.txt,true);if(nav.thenR&&nav.thenR.txt===nav.then)thenSet(nav.thenR);else $('sub').textContent=nav.then||(navSub!=null?nbsp(navSub):sub);""")
rep("""function setBanner(level,big,sub,navSub){""","""function thenSet(t){   // Wersja 256: „Potem:” z małą ikoną następnego manewru i tablicami numerów dróg; „Zaraz potem:”, gdy następny manewr jest tuż za obecnym
  const e=$('sub');e.textContent='';e.classList.toggle('soon',!!t.soon);
  const L=document.createElement('span');L.className='thL';L.textContent=t.soon?'Zaraz potem:':'Potem:';
  const I=document.createElementNS('http://www.w3.org/2000/svg','svg');I.setAttribute('viewBox','0 0 40 40');I.setAttribute('class','thI');I.setAttribute('aria-hidden','true');I.innerHTML=navIcon(t.ic);
  e.append(L,' ',I,t.vb);   // ikona z odstępem z CSS – tekst („Potem: Skręć w lewo · …”) bez podwójnej spacji
  if(t.sh.length||t.lb){e.append(' · ');t.sh.forEach((r,j)=>{if(j)e.append(' ');const q=document.createElement('span');q.className='rsh '+refCls(r);q.textContent=r;e.append(q)});if(t.lb)e.append((t.sh.length?' ':'')+t.lb)}
}
function setBanner(level,big,sub,navSub){""")
rep("""  nav={txt:cur.txt,vb:cur.vb,sh:cur.sh,lb:cur.lb,icon:navIcon(cur.ic),dist:fmtD(d),d,i,then:""",
"""  let thenR=null;   // Wersja 256: następny manewr do linii „Potem” (ikona bez numeru zjazdu – w małej ikonie byłby nieczytelny)
  if(i+1<st.length){const nx=st[i+1],via=nx.type==='arrive'&&i+1<st.length-1,c=via?{vb:'przystanek po drodze',ic:'arrive',sh:[],lb:''}:navStep(nx,true);
    thenR={vb:c.vb,ic:String(c.ic||'straight').replace(/^(rb\\|[^|]*\\|).*$/,'$1'),sh:c.sh||[],lb:c.lb||'',soon:nx.off-st[i].off<150}}
  nav={thenR,txt:cur.txt,vb:cur.vb,sh:cur.sh,lb:cur.lb,icon:navIcon(cur.ic),dist:fmtD(d),d,i,then:""")
rep("""'arrive'&&i+1<st.length-1?'przystanek po drodze':navStep(st[i+1],true).txt):''};
  laneUpdate(st,i,d);""","""'arrive'&&i+1<st.length-1?'przystanek po drodze':navStep(st[i+1],true).txt):''};
  if(thenR)thenR.txt=nav.then;   // linia z ikoną tylko dla tego samego „Potem” (gdy ktoś podmieni nav.then – zwykły tekst)
  laneUpdate(st,i,d);""")
rep("""    m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');return}""",
"""    // Wersja 256: z przystankiem po drodze – godzina przyjazdu na najbliższy przystanek i do celu
    const st=route.steps,vi=st&&st.length>2?st.findIndex((x,k)=>x.type==='arrive'&&k<st.length-1&&x.off>al+30):-1;
    if(vi>=0){const mv=Math.max(1,Math.round(Math.max(0,routeT(route,st[vi].off)-routeT(route,al))/60)),ev=new Date(Date.now()+mv*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
      m.textContent=fmtMin(mins);sb.textContent='przystanek '+ev+' · cel '+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');return}
    m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+eta+(route.jamD!=null?' · korek za '+fmtD(route.jamD):'');return}""")
rep('<span id="ver">wersja 255<','<span id="ver">wersja 256<')
open(dst,'w').write(s);print('zapisano',dst)
