# Wersja 311: odległości i liczby w komunikatach – poprawna polszczyzna
# - „Za 1,0 kilometra przejazd kolejowy”, „Do celu zostało 2,0 kilometra”, „Najbliższy przejazd kolejowy za 3,0 kilometra” → „Za kilometr …”,
#   „Do celu zostały 2 kilometry”, „… za 3 kilometry” (pełne kilometry bez „,0”; nowa funkcja kmSay); „Do celu został kilometr”
# - odpoczynek: „parking za około 2,0 kilometra” → „za około 2 kilometrów” (w mowie „około dwóch kilometrów”)
# - „Na trasie zostało 2 przejazdy kolejowe” → „zostały 2 przejazdy kolejowe”
# - stromy zjazd: „przez 22 kilometrów” → „przez 22 kilometry”, „przez 1 kilometr” → „przez kilometr”
# - rozkład jazdy: „sprzed 1 dób” → „sprzed 1 doby”
# - diagnostyka przejazdów: „2 przejazdów” → „2 przejazdy”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)

rep("""function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""",
"""function kmSay(d,mr,gen){   // Wersja 311: odległość w zdaniu z jedną cyfrą po przecinku – „kilometr”, „1,4 kilometra”, „2 kilometry”, „12 kilometrów”, „800 metrów”
  // (dotąd „1,0 kilometra”, „2,0 kilometra”); mr – zaokrąglenie metrów (10, 50, 100); gen – po „około” (dopełniacz): „około 2 kilometrów”, „około 1 kilometra”
  mr=mr||10;const m=Math.round(d/mr)*mr;if(m<1000)return Math.max(mr,m)+' metrów';
  const r=Math.round(d/100)/10;
  return r%1?String(r).replace('.',',')+' kilometra':gen?r+(r===1?' kilometra':' kilometrów'):r===1?'kilometr':r+' '+kmhW(r);
}
function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""")
# ostrzeżenie o pociągu przy przejeździe (z wyprzedzeniem)
rep("""say('e'+c.id,'Za '+(d>=1000?(d/1000).toFixed(1).replace('.',',')+' kilometra':Math.round(d/100)*100+' metrów')+' przejazd kolejowy. Według '""",
    """say('e'+c.id,'Za '+kmSay(d,100)+' przejazd kolejowy. Według '""")
# zmęczenie – najbliższe miejsce postoju
rep("""+' za około '+(nd>=1000?(nd/1000).toFixed(1).replace('.',',')+' kilometra':Math.round(nd/100)*100+' metrów')+'.':'';""",
    """+' za około '+kmSay(nd,100,1)+'.':'';""")
# ile do celu
rep("""  const km=rem>=995?(rem/1000).toFixed(1).replace('.',',')+' kilometra':Math.round(rem/10)*10+' metrów';""",
    """  const km=kmSay(rem),r=Math.round(rem/100)/10,zw=Math.round(rem/10)*10<1000||r%1?'zostało':plF(r,'został','zostały','zostało');   // Wersja 311: „zostały 2 kilometry”, „został kilometr”""")
rep("""  return 'Do celu zostało '+km+', około '+tt+'. Przyjazd o '""","""  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd o '""")
# polecenia głosowe: ile przejazdów, najbliższy przejazd, kiedy pociąg
rep("""'Na trasie '+(n===1?'został 1 przejazd kolejowy':'zostało '+n+' '+((n%10>=2&&n%10<=4&&(n%100<10||n%100>=20))?'przejazdy kolejowe':'przejazdów kolejowych'))""",
    """'Na trasie '+(n===1?'został 1 przejazd kolejowy':plF(n,'','zostały','zostało')+' '+plN(n,'','przejazdy kolejowe','przejazdów kolejowych'))""")
rep("""reply(c?'Najbliższy przejazd kolejowy za '+(c.d>=1000?(c.d/1000).toFixed(1).replace('.',',')+' kilometra':Math.round(c.d/10)*10+' metrów')+""",
    """reply(c?'Najbliższy przejazd kolejowy za '+kmSay(c.d)+""")
rep("""      const L=xDepartures(c),dd=c.d>=1000?(c.d/1000).toFixed(1).replace('.',',')+' kilometra':Math.round(c.d/10)*10+' metrów';""",
    """      const L=xDepartures(c),dd=kmSay(c.d);""")
# stromy zjazd
rep("""const demKmW=m=>{const k=m/1000;if(k<1)return Math.max(50,Math.round(m/50)*50)+' metrów';const r=Math.round(k*10)/10;if(Math.abs(r-Math.round(r))<.05){const q=Math.round(r);return q+(q===1?' kilometr':q<=4?' kilometry':' kilometrów')}return String(r).replace('.',',')+' kilometra'};""",
    """const demKmW=m=>kmSay(m,50);   // Wersja 311: „przez kilometr”, „przez 22 kilometry” (dotąd „22 kilometrów”)""")
# rozkład sprzed … dób
rep("""function ttStaleNote(){return ttStale?'rozkład jazdy sprzed '+Math.round((ymdMs(wToday())-ymdMs(ttStale))/864e5)+' dób – nie udało się pobrać nowszego':''}""",
    """function dobW(n){return n===1?'1 doby':n+' dób'}   // Wersja 311: „sprzed 1 doby”, „sprzed 3 dób” (dotąd „sprzed 1 dób”)
function ttStaleNote(){return ttStale?'rozkład jazdy sprzed '+dobW(Math.round((ymdMs(wToday())-ymdMs(ttStale))/864e5))+' – nie udało się pobrać nowszego':''}""")
rep("""+' – rozkład sprzed '+Math.round((ymdMs(today)-ymdMs(stale))/864e5)+' dób, próbuję pobrać nowszy');""",
    """+' – rozkład sprzed '+dobW(Math.round((ymdMs(today)-ymdMs(stale))/864e5))+', próbuję pobrać nowszy');""")
# diagnostyka przejazdów
rep("""+', '+c.n+' przejazdów – sieć: '+f:c.n+' przejazdów, '+(c.f?'pełna':'częściowa')""",
    """+', '+plN(c.n,'przejazd','przejazdy','przejazdów')+' – sieć: '+f:plN(c.n,'przejazd','przejazdy','przejazdów')+', '+(c.f?'pełna':'częściowa')""")
rep('<span id="ver">wersja 310<','<span id="ver">wersja 311<')
open(dst,'w').write(s);print('zapisano',dst)
