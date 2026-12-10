# Wersja 238: bez surowych komunikatów przeglądarki w tekstach dla kierowcy:
# 1) plan trasy: „bez danych o ruchu (Failed to fetch)” / „(TomTom HTTP 429)” → zrozumiały powód po polsku
#    (brak połączenia z TomTom, wyczerpany dzienny limit TomTom, TomTom nie przyjął klucza, serwer TomTom nie odpowiada);
# 2) wyszukiwarka („Wyszukiwanie niedostępne: Failed to fetch”), pobieranie mapy i trasy offline, porównanie godzin wyjazdu,
#    sprawdzenie bazy zgłoszeń – komunikat „brak połączenia z internetem albo serwer nie odpowiada…” zamiast tekstu przeglądarki
#    („Failed to fetch”, na iPhonie „Load failed”); w wyszukiwarce tekst wstawiany jako tekst, nie HTML;
# 3) czas przejazdu ponad godzinę wszędzie jako „3 h 7 min” (dotąd m.in. „187 min” w planie trasy i na kartach tras), pełne godziny bez „0 min”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""(ttKey?' · bez danych o ruchu ('+ttErr+')':""","""(ttKey?' · bez danych o ruchu ('+ttErrTxt(ttErr)+')':""")
rep("""// komunikat błędu bez surowych tekstów przeglądarki („Failed to fetch” itp.)
function netErr(e){""","""// Wersja 238: powód braku danych o ruchu po polsku (dotąd surowy tekst: „Failed to fetch”, „TomTom HTTP 429”)
function ttErrTxt(m){
  m=String(m||'');const h=/HTTP\\s?(\\d{3})/.exec(m),c=h?+h[1]:0;
  if(c===401||c===403)return 'TomTom nie przyjął klucza';
  if(c===429)return 'wyczerpany dzienny limit TomTom';
  if(c>=500)return 'serwer TomTom nie odpowiada';
  if(/Failed to fetch|NetworkError|Load failed|network|fetch|timeout|abort/i.test(m))return 'brak połączenia z TomTom';
  return m||'brak odpowiedzi TomTom';
}
// komunikat błędu bez surowych tekstów przeglądarki („Failed to fetch” itp.)
function netErr(e){""")
rep("""}catch(e){sg.innerHTML='<div>Wyszukiwanie niedostępne: '+e.message+'</div>'}""","""}catch(e){sg.innerHTML='';const d=document.createElement('div');d.textContent='Wyszukiwanie niedostępne: '+netErr(e);sg.appendChild(d)}   // Wersja 238: bez „Failed to fetch”""")
rep("""try{await routeOffline(route,st)}catch(e){st('Nie udało się pobrać: '+e.message)}""","""try{await routeOffline(route,st)}catch(e){st('Nie udało się pobrać: '+netErr(e))}""")
rep("""}catch(e){box.textContent='Nie udało się porównać: '+e.message}""","""}catch(e){box.textContent='Nie udało się porównać: '+netErr(e)}""")
rep("""  catch(e){st.textContent='Nie udało się: '+e.message}""","""  catch(e){st.textContent='Nie udało się: '+netErr(e)}""")
rep("""}catch(e){st('Błąd: '+e.message)}""","""}catch(e){st('Błąd: '+netErr(e))}""",2)
# 3) czas przejazdu ponad godzinę jako „3 h 7 min” (dotąd w planie trasy, kartach tras, porównaniu godzin, historii, podsumowaniu „187 min”;
#    w podglądzie trasy „3 godz. 7 min”, na dolnym pasku „2 h 0 min”) – wszędzie jednakowo, pełne godziny bez „0 min”
rep("""function fmtMin(m){return m<60?m+' min':Math.floor(m/60)+' h '+(m%60)+' min'}""","""function fmtMin(m){m=Math.max(0,Math.round(+m||0));return m<60?m+' min':Math.floor(m/60)+' h'+(m%60?' '+(m%60)+' min':'')}   // Wersja 238: pełne godziny bez „0 min”""")
rep("""'Trasa: '+Math.round(r.duration/60)+' min · '""","""'Trasa: '+fmtMin(r.duration/60)+' · '""")
rep("""$('rinfo').textContent='Wybrana trasa: '+Math.round(r.duration/60)+' min · '""","""$('rinfo').textContent='Wybrana trasa: '+fmtMin(r.duration/60)+' · '""")
rep("""'<span class="rcm"><span class="rct"><b>'+mn+' min</b>'""","""'<span class="rcm"><span class="rct"><b>'+fmtMin(mn)+'</b>'""")
rep("""t=(i+1)+' · '+Math.round(r.duration/60)+' min'""","""t=(i+1)+' · '+fmtMin(r.duration/60)""")
rep("""bt.lastChild.textContent=Math.round(x.dur/60)+' min'""","""bt.lastChild.textContent=fmtMin(x.dur/60)""")
rep("""hbSet(x.label+' · '+dm+' min'""","""hbSet(x.label+' · '+fmtMin(dm)""")
rep("""return ' · zwykle '+Math.round(t.avg/60)+' min'""","""return ' · zwykle '+fmtMin(t.avg/60)""")
rep("""[[Math.round(dur/60)+' min','czas']""","""[[fmtMin(dur/60),'czas']""")
rep("""+' · '+pl1(x.km)+' km · '+x.min+' min'+(x.est!=null?' (plan '+x.est+' min)':'')""","""+' · '+pl1(x.km)+' km · '+fmtMin(x.min)+(x.est!=null?' (plan '+fmtMin(x.est)+')':'')""")
rep("""+Math.max(1,Math.round((t.l-t.t0)/60000))+' min · '""","""+fmtMin(Math.max(1,(t.l-t.t0)/60000))+' · '""")
rep("""const mn=Math.round(r.duration/60),t=mn>=60?Math.floor(mn/60)+' godz. '+(mn%60)+' min':mn+' min';""","""const mn=Math.round(r.duration/60),t=fmtMin(mn);""")
rep('<span id="ver">wersja 237<','<span id="ver">wersja 238<')
open(dst,'w').write(s);print('zapisano',dst)
