# Wersja 254: punkty orientacyjne przy manewrach (jak w Mapach Google): „Na światłach skręć w prawo” – gdy przy skrzyżowaniu są światła,
# „Za przejazdem skręć w lewo” – gdy tuż przed skrętem trasa przecina tory; to samo w zapowiedzi głosowej. Długi czasownik na banerze w dwóch wierszach
# (dotąd ucinany wielokropkiem, np. „Wjedź na zjazd lekko w pr…”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 254: długi czasownik wskazówki w dwóch wierszach (bez ucinania) ===== */
#banner #big .vb.lg{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;line-height:1.08;padding-bottom:1px}   /* krój bez zmian (czytelność: co najmniej 15 px) */
/* ===== END Wersja 254 ===== */
"""
rep("""/* ===== END Wersja 253 ===== */
</style>""","""/* ===== END Wersja 253 ===== */
"""+css+"""</style>""")
rep("""function navStep(st,far){   // far: do tego manewru jest jeszcze kawałek drogi (dla dojazdu: „Cel podróży” zamiast „Dojechałeś”)""",
"""// Wersja 254: punkt orientacyjny przy skręcie – światła (sygnalizator do 35 m od punktu manewru) albo przejazd kolejowy na trasie 15–150 m przed skrętem
// (jeszcze przed autem). Tylko zwykłe skręty w lewo / w prawo (nie lekkie, nie ronda i zjazdy).
function navMark(st){
  if(!st||!route||!route.pts||route.pts.length<2||st.off==null||!/^(turn|end of road|continue)$/.test(st.type))return '';
  const m=st.mod||'';if(!(m.includes('left')||m.includes('right'))||m.includes('slight'))return '';
  const q=routeAt(route,st.off);
  if(typeof signs!=='undefined'&&signs&&signs.lights&&signs.lights.some(l=>dist(q[0],q[1],l.lat,l.lon)<35))return 'lights';
  if(route.xs&&route.xs.some(c=>{const rc=routeCross(c);return rc&&rc.off<20&&rc.along>route.along+10&&st.off-rc.along>=15&&st.off-rc.along<=150}))return 'rail';
  return '';
}
const MK_TXT={lights:'Na światłach',rail:'Za przejazdem'},MK_SAY={lights:'na światłach',rail:'tuż za przejazdem kolejowym'};
function navStep(st,far){   // far: do tego manewru jest jeszcze kawałek drogi (dla dojazdu: „Cel podróży” zamiast „Dojechałeś”)""")
rep("""  // Wersja 250: po czasowniku numer drogi (tablica) i nazwa ulicy albo kierunek z drogowskazu; txt – to samo zwykłym tekstem
  txt=txt.trim();const vb=txt;""","""  if(st.mk&&MK_TXT[st.mk]&&(L||R))txt=MK_TXT[st.mk]+' skręć '+adv;   // Wersja 254: „Na światłach skręć w prawo”, „Za przejazdem skręć w lewo”
  // Wersja 250: po czasowniku numer drogi (tablica) i nazwa ulicy albo kierunek z drogowskazu; txt – to samo zwykłym tekstem
  txt=txt.trim();const vb=txt;""")
rep("""  const d=Math.max(0,st[i].off-route.along),cur=navStep(st[i],d>40);""","""  const d=Math.max(0,st[i].off-route.along);
  if(d<450&&!st[i].mk){try{const k=navMark(st[i]);if(k)st[i].mk=k}catch(e){}}   // Wersja 254: punkt orientacyjny (raz znaleziony zostaje – dane świateł mogą dojść później)
  const cur=navStep(st[i],d>40);""")
rep("""      const a=[];if(st[i].type!=='depart')a.push({tts:'Za '+dm+' metrów'});""",
"""      const a=[];if(st[i].type!=='depart')a.push({tts:'Za '+dm+' metrów'+(st[i].mk&&MK_SAY[st[i].mk]?', '+MK_SAY[st[i].mk]:'')});""")
rep("""    say('n'+i+'.'+route.sid,'Za '+dm+' metrów '+t.charAt(0).toLowerCase()+t.slice(1)+dv+(lw?'. '+lw.full:''),[120],t+dv+(lw?'. '+lw.short:''));""",
"""    const mk=st[i].mk&&MK_SAY[st[i].mk]?MK_SAY[st[i].mk]:'';   // Wersja 254: „Za 200 metrów, na światłach, proszę skręcić w prawo”
    say('n'+i+'.'+route.sid,'Za '+dm+' metrów'+(mk?', '+mk+',':'')+' '+t.charAt(0).toLowerCase()+t.slice(1)+dv+(lw?'. '+lw.full:''),[120],(mk?mk.charAt(0).toUpperCase()+mk.slice(1)+' '+t.charAt(0).toLowerCase()+t.slice(1):t)+dv+(lw?'. '+lw.short:''));""")
# długi czasownik: dwa wiersze mniejszym krojem
rep("""  e.append(mk('vb',n.vb),mk('sep',' · '),st);
}""","""  const v=mk('vb',n.vb);if(n.vb.length>22)v.classList.add('lg');   // Wersja 254: długi czasownik – dwa wiersze
  e.append(v,mk('sep',' · '),st);
}""")
rep("""  e.textContent='';if(i>0)e.append(mk('vb',t.slice(0,i)),mk('sep',' · '),mk('st',t.slice(i+3)));else e.append(mk('st',t));""",
"""  e.textContent='';if(i>0){const v=mk('vb',t.slice(0,i));if(i>22)v.classList.add('lg');e.append(v,mk('sep',' · '),mk('st',t.slice(i+3)))}else e.append(mk('st',t));""")
rep('<span id="ver">wersja 253<','<span id="ver">wersja 254<')
open(dst,'w').write(s);print('zapisano',dst)
