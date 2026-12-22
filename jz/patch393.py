# Wersja 393: polecenia głosowe z nowym celem („jedź do domu”, „jedź do Krakowa”, nazwa z ulubionych, „jedź do ostatniego celu”, sama nazwa
# miejsca → „Jedź”) wyznaczają trasę od auta, bez przystanków i bez startu wpisanego wcześniej w planerze. Dotąd przystanki z planera
# (niewidocznego przy poleceniu głosowym) dopisywały się do nowej trasy, a start wpisany w planerze zamiast GPS dawał trasę z innego miejsca.
# Przystanki dodaje się nadal głosem („dodaj przystanek …”) albo w planerze
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""reply('Prowadzę do '+nm);pickDest({label:pl.label,lat:pl.lat,lon:pl.lon});F.from.el.value='';F.from.pt=null;""",
"""reply('Prowadzę do '+nm);tripFresh();pickDest({label:pl.label,lat:pl.lat,lon:pl.lon});""")
rep("""      F.to.el.value=l[0].label;F.to.pt={lat:l[0].lat,lon:l[0].lon,label:l[0].label};""","""      tripFresh();F.to.el.value=l[0].label;F.to.pt={lat:l[0].lat,lon:l[0].lon,label:l[0].label};""")
rep("""          const go=async()=>{F.to.el.value=it.label;F.to.pt={lat:it.lat,lon:it.lon,label:it.label};""","""          const go=async()=>{tripFresh();F.to.el.value=it.label;F.to.pt={lat:it.lat,lon:it.lon,label:it.label};""")
rep("""reply('Prowadzę do: '+fv.title);F.to.el.value=lab;""","""reply('Prowadzę do: '+fv.title);tripFresh();F.to.el.value=lab;""")
rep("""          const go=async()=>{F.to.el.value=lab;""","""          const go=async()=>{tripFresh();F.to.el.value=lab;""")
rep("""const it=R[0],nm=it.label.split(',')[0];reply('Prowadzę do: '+nm);F.to.el.value=it.label;""","""const it=R[0],nm=it.label.split(',')[0];reply('Prowadzę do: '+nm);tripFresh();F.to.el.value=it.label;""")
rep("""function viaDrop(){""","""// Wersja 393: nowa trasa głosem – od auta (GPS), bez przystanków z planera
function tripFresh(){
  F.from.el.value='';F.from.pt=null;
  ['via','via2','via3'].forEach(k=>{F[k].el.value='';F[k].pt=null});
  $('via2w').style.display='none';$('via3w').style.display='none';$('addvia').style.display='';
}
function viaDrop(){""")
rep('<span id="ver">wersja 392<','<span id="ver">wersja 393<')
open(dst,'w').write(s);print('zapisano',dst)
