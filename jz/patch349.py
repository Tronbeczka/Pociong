# Wersja 349: tryb HUD – ograniczenie prędkości (czerwony pierścień, na szybie bez białej plamy), prędkość na czerwono po przekroczeniu,
# pod komunikatem czas do celu, odległość i godzina przyjazdu (jak w Sygic HUD). Dotąd HUD nie pokazywał ani ograniczenia, ani przyjazdu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
V=349
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja %d ===== */"""%(V-2),"""/* ===== END Wersja %d ===== */
/* ===== Wersja %d: HUD – ograniczenie prędkości, przekroczenie, przyjazd ===== */
#hudSpdB{position:relative}
#hudLim{position:absolute;left:100%%;top:6%%;margin-left:3vw;width:15vw;height:15vw;max-width:110px;max-height:110px;box-sizing:border-box;border-radius:50%%;border:1.7vw solid #ff5252;
  display:flex;align-items:center;justify-content:center;font-size:6.4vw;font-weight:800;line-height:1;color:#fff}
#hudLim[hidden]{display:none}
#hudLim.imp{border-style:dashed;opacity:.7}
#hud.over #hudSpd{color:#ff5252}
#hudTrip{font-size:4.2vw;opacity:.6;margin-top:2vw;font-family:Barlow,system-ui,sans-serif;font-weight:600}
#hudTrip:empty{display:none}
@media (orientation:landscape){   /* w poziomie znak obok prędkości w układzie (zawija się razem z nią, nie wychodzi poza ekran) */
  #hudSpdB{display:grid;grid-template-columns:auto;column-gap:2.5vh;align-items:center}
  #hudSpd{grid-column:1;grid-row:1}#hudU{grid-column:1;grid-row:2}
  #hudLim{position:static;grid-column:2;grid-row:1 / span 2;margin:0;width:17vh;height:17vh;border-width:1.8vh;font-size:7.5vh}
  #hudTrip{font-size:4.6vh;margin-top:1.4vh}
}
/* ===== END Wersja %d ===== */"""%(V-2,V,V))
rep('<div><div id="hudSpd">0</div><div id="hudU">km/h</div></div>','<div id="hudSpdB"><div id="hudSpd">0</div><div id="hudU">km/h</div><div id="hudLim" hidden></div></div>')
rep('<div id="hudSub"></div></div></div></div>','<div id="hudSub"></div><div id="hudTrip"></div></div></div></div>')
rep("""    const c=$('banner').className;H.classList.toggle('warn',/warn/.test(c));H.classList.toggle('bad',/bad/.test(c));
  };""","""    const c=$('banner').className;H.classList.toggle('warn',/warn/.test(c));H.classList.toggle('bad',/bad/.test(c));
    // Wersja %d: ograniczenie prędkości i przekroczenie (jak przy prędkościomierzu na mapie), czas i godzina przyjazdu
    const L=$('lim'),hl=$('hudLim'),lon=!!L&&L.style.display==='flex';hl.hidden=!lon;
    if(lon){hl.textContent=$('limv').textContent;hl.classList.toggle('imp',L.classList.contains('imp'))}
    H.classList.toggle('over',lon&&$('speed').classList.contains('over'));
    const tr=typeof route!=='undefined'&&route&&route.len>0&&!window.preview;
    $('hudTrip').textContent=tr?($('bmain').textContent+' · '+$('bsub').textContent):'';
  };"""%V)
rep('<span id="ver">wersja %d<'%(V-1),'<span id="ver">wersja %d<'%V)
open(dst,'w').write(s);print('zapisano',dst)
