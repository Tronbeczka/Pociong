# Wersja 336: „Polecenia głosowe” – przykłady w nazwanych grupach („Dokąd jechać”, „W czasie jazdy”, „W nagłej sytuacji”, „Dźwięk”…),
# łatwiej znaleźć potrzebne polecenie na długiej liście (12 grup); długie okienka otwierają się od początku treści (dotąd fokus na „OK”
# przewijał listę na sam dół), przyciski okienka przyklejone do dołu – widoczne także przy długiej treści
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 305 ===== */""","""/* ===== END Wersja 305 ===== */
/* ===== Wersja 336: nazwy grup w „Polecenia głosowe” ===== */
#dlg p .vht{display:block;margin:14px 0 5px;font-size:.8rem;font-weight:700;letter-spacing:.01em;color:var(--u-ink2,#586372);text-align:left}
#dlg p .vhh+.vht{margin-top:2px}
#dlg p .vht+.nw{margin-bottom:0}
body.night #dlg p .vht{color:#aab4c3}
/* długie okienko: przyciski zawsze widoczne na dole, treść od początku */
#dlg .dlgb{position:sticky;bottom:-16px;margin:0 0 -16px;padding:10px 0 16px;background:var(--u-surf,#fff);box-shadow:0 -10px 12px -8px var(--u-surf,#fff)}
/* ===== END Wersja 336 ===== */""")
# okienko otwiera się od początku treści (fokus na „OK” przewijał długą listę na sam dół)
rep("""else ok.focus()}catch(e){}},60);""","""else{ok.focus({preventScroll:true});const c=d.querySelector('.dlgc');if(c)c.scrollTop=0}}catch(e){}},60);   // Wersja 336: bez przewijania na dół""")
rep("""function voiceHelp(){""","""const VHT=['Dokąd jechać','W czasie jazdy','Gdzie jestem i przejazdy','W nagłej sytuacji','Zgłoszenia dla innych kierowców','Po drodze','Przystanki',
  'Ograniczenia prędkości','Unikanie dróg','Parkowanie','Dźwięk','Mapa i trasa'];   // Wersja 336: nazwy grup przykładów (kolejność jak w VHELP)
function voiceHelp(){""")
rep("""    for(const x of items){const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)}}""",
    """    items.forEach((x,i)=>{if(VHT[i]){const h=document.createElement('b');h.className='vht';h.textContent=VHT[i];P.append(h)}const sp=document.createElement('span');sp.className='nw';sp.textContent=x;P.append(sp)})}""")
rep('<span id="ver">wersja 335<','<span id="ver">wersja 336<')
open(dst,'w').write(s);print('zapisano',dst)
