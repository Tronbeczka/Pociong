# Wersja 319: polecenia głosowe – więcej sposobów, by powiedzieć „jedź do …”
# „jak dojechać do …”, „chcę jechać do …”, „chcę wrócić do domu”, „wyznacz trasę do …”, „pokaż drogę do …”, „trasa do …”, „nawigacja do …”,
# „wracamy do domu” – jak „jedź do …” (dom i praca, zaparkowane auto, najbliższa stacja / ładowarka / parking, dowolne miejsce); dotąd „Nie rozumiem”;
# „pokaż całą trasę” działa także zaraz po wyznaczeniu trasy (zanim auto ruszy) i w podglądzie trasy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
OLDV=r"(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\s+(?:mnie\s+)?"
VERB=(r"(?:(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\s+(?:mnie\s+)?"
      r"|jak\s+(?:dojechać|dojechac|dojadę|dojade|dotrzeć|dotrzec)\s+"
      r"|(?:chcę|chce)\s+(?:jechać|jechac|pojechać|pojechac|dojechać|dojechac|wrócić|wrocic)\s+"
      r"|(?:wyznacz|pokaż|pokaz)\s+(?:mi\s+)?(?:trasę|trase|drogę|droge)\s+"
      r"|(?:trasa|droga|nawigacja)\s+|(?:wracam|wracamy)\s+)")
rep(r"""    if((m=t.match(/^(?:jedź|jedz|prowadź|nawiguj|zawieź|zawiez)\s+(?:mnie\s+)?(?:do\s+)?(domu|dom|pracy|praca)$/))){""",
    r"""    if((m=t.match(/^"""+VERB+r"""(?:do\s+)?(domu|dom|pracy|praca)$/))){   // Wersja 319: także „jak dojechać do domu”, „chcę wrócić do domu”, „wracamy do domu”""")
rep(r"""    }else if(/^(?:jedź|jedz|prowadź|prowadz|nawiguj|zaprowadź|zaprowadz)\s+(?:mnie\s+)?do\s+(?:mojego\s+|zaparkowanego\s+)?(?:auta|samochodu)$|""",
    r"""    }else if(/^"""+VERB+r"""do\s+(?:mojego\s+|zaparkowanego\s+)?(?:auta|samochodu)$|""")
rep(r"""    }else if((m=t.match(/^"""+OLDV+r"""(?:do|na)\s+(?:(?:najbliższ|""",
    r"""    }else if((m=t.match(/^"""+VERB+r"""(?:do|na)\s+(?:(?:najbliższ|""")
rep(r"""    }else if((m=t.match(/^"""+OLDV+r"""(?:do|na)\s+(.+)/))){   // Wersja 310: także „zawieź mnie do …”, „jedź na lotnisko"""+'"',
    r"""    }else if((m=t.match(/^"""+VERB+r"""(?:do|na)\s+(.+)/))){   // Wersja 310: także „zawieź mnie do …”, „jedź na lotnisko”; 319: „jak dojechać do …”, „wyznacz trasę do …”""")
# „pokaż całą trasę” po wyznaczeniu trasy głosem (planer otwarty, jazda jeszcze nie ruszyła) odpowiadało „Nie ma wyznaczonej trasy”
rep("""      if(!route||!nav||window.preview){reply('Nie ma wyznaczonej trasy');return}
      if(!(ovw&&freeCam))routeOverview();""","""      if(!route){reply('Nie ma wyznaczonej trasy');return}   // Wersja 319: także przed ruszeniem (dotąd „Nie ma wyznaczonej trasy”, gdy trasa już była)
      if(window.preview){try{fitFly(false)}catch(e){}reply('Pokazuję całą trasę');return}   // podgląd trasy z wybranego startu
      if(!(ovw&&freeCam))routeOverview();""")
rep('<span id="ver">wersja 318<','<span id="ver">wersja 319<')
open(dst,'w').write(s);print('zapisano',dst)
