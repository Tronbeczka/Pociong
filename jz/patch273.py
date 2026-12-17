# Wersja 273: miejsce udostępnione w trakcie jazdy („Udostępnij → Przejazd” przeładowuje stronę i trasa znika) – aplikacja pyta:
# „Trasa do: Praca – dodać „…” jako przystanek po drodze?” [Dodaj przystanek] [Wznów trasę] [Nie]. Przystanek trafia na początek listy przystanków
# przerwanej trasy (najwyżej 3), cel bez zmian. Bez przerwanej trasy (albo starszej niż 4 h, albo gdy udostępniono sam cel) – jak dotąd: podgląd miejsca.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if(r.pt){enterBrowse({title:r.label,sub:'Udostępnione miejsce',label:r.label,lat:r.pt.lat,lon:r.pt.lon});return}""",
    """    if(r.pt){enterBrowse({title:r.label,sub:'Udostępnione miejsce',label:r.label,lat:r.pt.lat,lon:r.pt.lon});shareResume(r,R0);return}""")
rep("""  const r=shareParse(ti,tx,ur);""","""  const r=shareParse(ti,tx,ur),R0=LSget('resume',null);   // przerwana trasa – odczyt przed podglądem miejsca (podgląd czyści trasę i jej zapis)""")
rep("""function shareParse(ti,tx,ur){""","""function shareResume(r,R){   // Wersja 273: udostępnione w trakcie jazdy – dodać jako przystanek do przerwanej trasy (R – jej zapis sprzed podglądu)?
  if(!R||!R.to||!(R.to.lat>-90&&R.to.lat<90)||Date.now()-R.t>4*3600000||dist(R.to.lat,R.to.lon,r.pt.lat,r.pt.lon)<100)return;
  const back=f=>{brwHome(true);setTimeout(f,300)};   // z podglądu miejsca z powrotem do auta, potem trasa
  setTimeout(()=>{if(!window.browse||route)return;
    evToast('🧭 Trasa do: '+String(R.to.label||'celu').slice(0,40),'Dodać „'+r.label.slice(0,40)+'” jako przystanek po drodze?',[
      ['Dodaj przystanek',()=>back(()=>resumeTrip(Object.assign({},R,{via:[{lat:r.pt.lat,lon:r.pt.lon}].concat(R.via||[]).slice(0,3)})))],
      ['Wznów trasę',()=>back(()=>resumeTrip(R))],
      ['Nie',()=>{}]],30000)},2500);
}
function shareParse(ti,tx,ur){""")
rep('<span id="ver">wersja 272<','<span id="ver">wersja 273<')
open(dst,'w').write(s);print('zapisano',dst)
