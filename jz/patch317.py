# Wersja 317: polecenia głosowe – zakończenie trasy i zgłoszenia
# - „zakończ trasę” w czasie jazdy kończy tylko prowadzenie: GPS i ostrzeżenia o przejazdach działają dalej (jak po dojechaniu do celu);
#   dotąd głos działał jak przycisk ✕ – wyłączał GPS i ostrzeżenia i wracał do ekranu startowego (podgląd trasy i jazda próbna – nadal jak ✕)
# - samo „anuluj”, „koniec”, „nieważne” – rezygnacja z polecenia („Dobrze.”); dotąd kończyło trasę. Trasę kończą „zakończ trasę”, „koniec trasy”,
#   „anuluj trasę”, „zakończ nawigację”
# - „zgłoś …” bez rozpoznanego rodzaju – panel zgłoszeń na ekranie i podpowiedź (dotąd „Nie rozumiem”); „zgłoś problem na drodze” nie jest już
#   zgłoszeniem błędu aplikacji
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(błąd|blad|problem)/.test(t)){bbReport""",
    """    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(błąd|blad|problem)/.test(t)&&!/(drog|drodz|jezdni|ulic|przejazd|przejeźd|przejezd)/.test(t)){bbReport""")
rep("""    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(ślisk|slisk|mgł|mgl|gołoled)/.test(t)){reportEvent('hazard');reply('Zgłaszam trudne warunki na drodze')
""","""    }else if(/zgłoś|zgłosz|zglos/.test(t)&&/(ślisk|slisk|mgł|mgl|gołoled)/.test(t)){reportEvent('hazard');reply('Zgłaszam trudne warunki na drodze')
    }else if(/zgłoś|zgłosz|zglos/.test(t)){$('repfab').click();reply('Co zgłosić? Wybierz na ekranie albo powiedz na przykład „zgłoś korek”.')   // Wersja 317: rodzaj nierozpoznany – panel zgłoszeń
""")
rep("""    }else if(/(zakończ|koniec|anuluj|stop trasa)/.test(t)){$('closeNav').click();reply('Zakończono trasę')}""",
    """    }else if(/(zakończ|zakoncz|koniec (trasy|nawigacji|prowadzenia|jazdy)|stop trasa|anuluj (trasę|trase|nawigacj|prowadzenie))/.test(t)){   // Wersja 317
      if(!route&&!window.preview){reply('Nie ma wyznaczonej trasy');return}
      if(watchId!=null&&!window.preview&&!demo&&!sim){   // w czasie jazdy: koniec prowadzenia, ostrzeżenia o przejazdach zostają (jak po dojechaniu do celu)
        clearRoute();$('then').style.display='none';setDist('');setBanner('ok','Trasa zakończona','Ostrzeżenia o przejazdach działają dalej');
        reply('Zakończono trasę. Ostrzeżenia o przejazdach działają dalej.')}
      else{$('closeNav').click();reply('Zakończono trasę')}}""")
rep("""    else{const q='Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.';""",
    """    else if(/^(anuluj|koniec|nieważne|niewazne|nie ważne|nie wazne|zapomnij|pomyłka|pomylka|nic|nic nie)$/.test(t)){reply('Dobrze.')}   // Wersja 317: rezygnacja z polecenia (dotąd „anuluj” i „koniec” kończyły trasę)
    else{const q='Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.';""")
rep('<span id="ver">wersja 316<','<span id="ver">wersja 317<')
open(dst,'w').write(s);print('zapisano',dst)
