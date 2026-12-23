# Wersja 411: karty tras – nazwa drogi wstawiana jako tekst (znaki „<”, „&” z danych mapy nie psują karty), a godzina przyjazdu odświeża się
# co 30 s, gdy planer jest otwarty i wyjazd jest „teraz” (dotąd po kilku minutach w planerze pokazywała godzinę z chwili wyznaczenia trasy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const km=(viaRoad(r)?(/^(A|S|DK|DW|E)\\d/.test(viaRoad(r))?'przez ':'przez: ')+viaRoad(r)+' · ':'')+(r.distance/1000).toFixed(1).replace('.',',')+' km'+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'')+
      (isFinite(r.duration)?' · przyjazd '+new Date((planRoute.dt instanceof Date?planRoute.dt.getTime():Date.now())+r.duration*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):'');   // Wersja 400""",
"""    const vr=viaRoad(r),vrH=String(vr).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);   // Wersja 411: nazwa jako tekst
    const km=(vr?(/^(A|S|DK|DW|E)\\d/.test(vr)?'przez ':'przez: ')+vrH+' · ':'')+(r.distance/1000).toFixed(1).replace('.',',')+' km'+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'')+
      (isFinite(r.duration)?' · <span class="arr" data-dur="'+Math.round(r.duration)+'">przyjazd '+altArr(r.duration)+'</span>':'');   // Wersja 400; 411: odświeżana""")
rep("""function renderAlts(){""","""// Wersja 411: godzina przyjazdu na kartach tras (od wybranej godziny wyjazdu albo od teraz) – odświeżana co 30 s przy otwartym planerze
function altArr(dur){return new Date((planRoute.dt instanceof Date?planRoute.dt.getTime():Date.now())+dur*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})}
setInterval(()=>{try{if($('pick').style.display==='none'||planRoute.dt instanceof Date)return;
  document.querySelectorAll('#altlist .arr[data-dur]').forEach(e=>{const t='przyjazd '+altArr(+e.dataset.dur);if(e.textContent!==t)e.textContent=t})}catch(e){}},30000);
function renderAlts(){""")
rep('<span id="ver">wersja 410<','<span id="ver">wersja 411<')
open(dst,'w').write(s);print('zapisano',dst)
