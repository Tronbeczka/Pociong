# Wersja 404: głos – kolejne naturalne polecenia, dotąd „Nie rozumiem”: „start” / „jedź” / „ruszamy” / „rozpocznij nawigację” (rusza od razu
# z wyznaczoną trasą, bez czekania 8 s; bez trasy – „Dokąd jedziemy?”), „zatrzymaj / przerwij nawigację” (jak „zakończ trasę”), „następny
# skręt” (jak „powtórz”), „inna trasa” / „trasa alternatywna” (jak „szybsza trasa”), „centruj” / „wróć do nawigacji” (widok jazdy),
# „gdzie jest stacja” (najbliższa stacja paliw), „otwórz ustawienia”, „dziękuję” („Proszę bardzo.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"""    }else if(/(powtórz|powtorz|jeszcze raz|następny manewr|nastepny manewr|co teraz|""",r"""    }else if(/(powtórz|powtorz|jeszcze raz|następny manewr|nastepny manewr|(następny|nastepny|kolejny) (skręt|skret|zakręt|zakret)|co teraz|""")
rep(r"""    }else if(/(szybsz\S* (trasa|trasę|trase|drog\S*)|""",r"""    }else if(/(szybsz\S* (trasa|trasę|trase|drog\S*)|^(inna|innej|inną|inna) (trasa|trasy|trasę|trase|droga|drogi|drogę|droge)$|alternatywn\S* (tras|drog)\S*|(tras|drog)\S* alternatywn\S*|""")
rep(r"""    }else if(/(zakończ|zakoncz|koniec (trasy|nawigacji|prowadzenia|jazdy)|stop trasa|anuluj (trasę|trase|nawigacj|prowadzenie))/.test(t)){""",
r"""    }else if(/(zakończ|zakoncz|koniec (trasy|nawigacji|prowadzenia|jazdy)|stop trasa|anuluj (trasę|trase|nawigacj|prowadzenie)|^(zatrzymaj|przerwij|wyłącz|wylacz)\s+(nawigację|nawigacje|nawigacja|prowadzenie|trasę|trase)$)/.test(t)){""")
rep(r"""    else if(/(wyśrodkuj|wysrodkuj|samochód|samochod|wróć do jazdy|wroc do jazdy|widok jazdy)/.test(t)){""",
r"""    else if(/(wyśrodkuj|wysrodkuj|samochód|samochod|wróć do jazdy|wroc do jazdy|widok jazdy|^(wy)?centruj( mapę| mape)?$|wróć do nawigacji|wroc do nawigacji|^(pokaż|pokaz) (mnie|moje auto|moją pozycję|moja pozycje)$)/.test(t)){""")
rep(r"""najblizsz\S* stacj|^stacja$)/.test(t)&&""",r"""najblizsz\S* stacj|^stacja$|gdzie (jest |są |sa )?(najbliższ\S* |najblizsz\S* )?stacj)/.test(t)&&""")
rep(r"""    }else if(/(dzień tygodnia|dzien tygodnia|""",r"""    }else if(/^(start|startuj|wystartuj|jedź|jedz|jedziemy|ruszamy|ruszaj|rusz|rozpocznij|zacznij)(\s+(nawigację|nawigacje|prowadzenie|trasę|trase|jazdę|jazde))?$/.test(t)){   // Wersja 404: rusz z wyznaczoną trasą
      const P=$('pick'),vis=!!P&&getComputedStyle(P).display!=='none';
      if(route&&window.preview&&!window.browse){reply('To podgląd trasy z wybranego startu. Żeby jechać, ustaw start: Twoja lokalizacja.');return}
      if(route&&vis&&!window.browse){if(voiceGo.stop)voiceGo.stop();P.style.display='none';exitPreview(true);startGps(false);reply('Ruszamy.');return}
      reply(route&&!window.browse?'Prowadzę.':'Dokąd jedziemy? Powiedz na przykład „jedź do domu” albo nazwę miejsca.')
    }else if(/^((otwórz|otworz|pokaż|pokaz)\s+)?ustawienia$/.test(t)){openSettings();reply('Ustawienia')   // Wersja 404
    }else if(/^(dziękuję|dziekuje|dzięki|dzieki|dziękuję bardzo|dziekuje bardzo|dzięki wielkie|dzieki wielkie)$/.test(t)){reply('Proszę bardzo.')   // Wersja 404
    }else if(/(dzień tygodnia|dzien tygodnia|""")
rep('<span id="ver">wersja 403<','<span id="ver">wersja 404<')
open(dst,'w').write(s);print('zapisano',dst)
