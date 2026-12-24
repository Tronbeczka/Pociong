# Wersja 480: prognoza pociągów – wszystkie pociągi w oknie czasu (dotąd tylko 8 najbliższych: na ruchliwej linii przejazd
# za 40 min wyglądał na „bez pociągu”), rozkład sięga 3 godzin – dalej „nie wiadomo”, a nie „brak pociągów”; zdanie o braku
# pociągów mówi, ile przejazdów objęła prognoza, gdy nie wszystkie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function xDepartures(c){","function xDepartures(c,n){   /* Wersja 480: n – ile pociągów (domyślnie 8, jak na tablicy); prognoza i „Przed nami” – wszystkie z 3 godzin */")
rep("  out.sort((a,b)=>a.t-b.t);return out.slice(0,8);","  out.sort((a,b)=>a.t-b.t);return out.slice(0,n||8);")
rep("try{L=xDepartures(c)}catch(e){}","try{L=xDepartures(c,99)}catch(e){}")
rep("const L=xDepartures(r.x);if(L===null)return '';","const L=xDepartures(r.x,99);if(L===null)return '';")
rep("""  const eta=(r,sh)=>dep+sh+Math.max(0,routeT(R,r.al)-t0);
""","""  const eta=(r,sh)=>dep+sh+Math.max(0,routeT(R,r.al)-t0);
  const H=now+10800-120;   /* Wersja 480: rozkład sięga 3 godzin – przejazd, na który dojedziemy później, to „nie wiadomo”, a nie „brak pociągów” */
  for(let i=dl.length-1;i>=0;i--)if(eta(dl[i],0)>H)dl.splice(i,1);
  if(!dl.length)return '';
  const cut=dl.length<rows.length?dl.length:0,inH=sh=>dl.every(r=>eta(r,sh)<=H);R.fcCut=cut;
""")
rep("if(!h0.length)return 'prognoza wg rozkładu: brak pociągów w Twoim czasie przejazdu (orientacyjnie)';",
    "if(!h0.length)return 'prognoza wg rozkładu: brak pociągów w Twoim czasie przejazdu'+(cut?' przy '+(cut===1?'najbliższym przejeździe':cut+' najbliższych przejazdach'):'')+' (orientacyjnie)';")
rep("  if(!when)for(const sh of [180,300,480,600,900,1200,1800])if(!hit(sh).length){t+=",
    "  if(!when)for(const sh of [180,300,480,600,900,1200,1800])if(inH(sh)&&!hit(sh).length){t+=")
rep("""    if(!k)return dt?o+'na przejazdach nie powinno być pociągów pasażerskich.':'Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.';""",
    """    if(!k)return (dt?o+'na przejazdach nie powinno być pociągów pasażerskich.':'Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.')+(R.fcCut?' Prognoza obejmuje '+(R.fcCut===1?'najbliższy przejazd':plN(R.fcCut,'najbliższy przejazd','najbliższe przejazdy','najbliższych przejazdów'))+' na trasie.':'');   /* Wersja 480 */""")
rep('<span id="ver">wersja 479<','<span id="ver">wersja 480<')
open(dst,'w').write(s);print('zapisano',dst)
