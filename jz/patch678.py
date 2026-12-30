# Wersja 678: planer z kilkoma trasami – gdy jedną trasą dojedziemy przed zamknięciem celu, a inną (później) po nim: przy tej drugiej znaczek „Cel zamknięty”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 675 ===== */\n",
    "/* ===== END Wersja 675 ===== */\n"
    "/* ===== Wersja 678: karta trasy – „Cel zamknięty” ===== */\n"
    ":is(body,body.night) #pick #altlist .alt .tg.shut{background:#fdecea;color:#a8231b}\n"
    "body.night #pick #altlist .alt .tg.shut{background:#3d1a17;color:#ff8f80}\n"
    "/* ===== END Wersja 678 ===== */\n")
rep("    if(!hu&&!st.open)try{ohAlt(pt,arr,r)}catch(e){}   // Wersja 675: czynna wtedy w pobliżu celu\n",
    "    if(!hu&&!st.open)try{ohAlt(pt,arr,r)}catch(e){}   // Wersja 675: czynna wtedy w pobliżu celu\n"
    "    try{ohAltTags(s,dep)}catch(e){}   // Wersja 678: znaczki „Cel zamknięty” na kartach tras\n")
rep("function ohAlt(pt,arr,r){",
r"""function ohAltTags(s,dep){   // Wersja 678: karty tras – „Cel zamknięty” przy trasie, którą dojedziemy już po zamknięciu, gdy inna – wcześniej – zdąży (nie przed otwarciem: wtedy wystarczy chwilę poczekać)
  const L=planRoute.alts,box=$('altlist');if(!box||!L||L.length<2)return;
  const P=ohP(s);if(!P)return;
  const A=L.map(r=>r&&isFinite(r.duration)?dep+r.duration*1000:NaN),
    sh=A.map(a=>{if(!isFinite(a))return null;let st=null;try{st=ohState(P,a)}catch(e){}return st?!st.open:null});
  [...box.querySelectorAll('.alt')].forEach((c,i)=>{if(sh[i]!==true||!sh.some((x,j)=>x===false&&A[j]<A[i])||c.querySelector('.tg.shut'))return;
    const rt=c.querySelector('.rct');if(!rt)return;
    const e=document.createElement('em');e.className='tg shut';e.textContent='Cel zamknięty';e.title='Tą trasą dojedziemy już po zamknięciu celu';rt.append(e)});
}
function ohAlt(pt,arr,r){""")
rep('<span id="ver">wersja 677<','<span id="ver">wersja 678<')
open(dst,'w').write(s);print('zapisano',dst)
