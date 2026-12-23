# Wersja 441: historia przejazdów – dotknięcie podróży pokazuje jej cel (podgląd miejsca z „Prowadź”), np. żeby pojechać tam znowu; dotyczy
# podróży zapisanych od tej wersji (z położeniem celu), także z klawiatury; dotąd wpisy były tylko do czytania
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 440 ===== */""","""/* ===== END Wersja 440 ===== */
/* ===== Wersja 441 ===== */
#histbox .it.go{position:relative;padding-right:30px;cursor:pointer;border-radius:10px}
#histbox .it.go::after{content:"";position:absolute;right:6px;top:50%;width:18px;height:18px;margin-top:-9px;background:var(--u-ink2);-webkit-mask:var(--ic-chev) center/contain no-repeat;mask:var(--ic-chev) center/contain no-repeat}
#histbox .it.go:active{background:var(--u-surf2)}
#histbox .it.go:focus-visible{outline:2px solid var(--u-acc);outline-offset:-2px}
/* ===== END Wersja 441 ===== */""")
rep("""x:trip.xs?trip.xs.size:0,xw:Math.round(trip.xw||0)});/* Wersja 437: przejazdy kolejowe i czekanie */""","""x:trip.xs?trip.xs.size:0,xw:Math.round(trip.xw||0),lat:trip.b?+(+trip.b.lat).toFixed(5):undefined,lon:trip.b?+(+trip.b.lon).toFixed(5):undefined});/* Wersja 437: przejazdy kolejowe i czekanie; 441: położenie celu */""")
rep("""      (x.x>0?' · przejazdy kolejowe: '+x.x+(x.xw>=60?', czekanie '+fmtMin(x.xw/60):''):'');   // Wersja 437
    b.appendChild(d)});""","""      (x.x>0?' · przejazdy kolejowe: '+x.x+(x.xw>=60?', czekanie '+fmtMin(x.xw/60):''):'');   // Wersja 437
    if(isFinite(x.lat)&&isFinite(x.lon)&&x.lat!=null&&x.lon!=null){   // Wersja 441: cel podróży – podgląd miejsca z „Prowadź”
      d.classList.add('go');d.setAttribute('role','button');d.tabIndex=0;
      d.onclick=()=>{b.style.display='none';placePick({title:x.to,sub:'',label:x.to,lat:+x.lat,lon:+x.lon})};
      d.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();d.onclick()}}}
    b.appendChild(d)});""")
rep('<span id="ver">wersja 440<','<span id="ver">wersja 441<')
open(dst,'w').write(s);print('zapisano',dst)
