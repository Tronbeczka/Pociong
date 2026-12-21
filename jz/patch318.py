# Wersja 318: polecenia głosowe – przełączniki
# - „wyłącz tryb nocny” włączało dotąd tryb nocny (pasowało do „tryb nocny”) – teraz tryb dzienny; „wyłącz tryb dzienny” – nocny
# - „tryb ciemny” / „tryb jasny” – jak „tryb nocny” / „tryb dzienny” (dotąd „Nie rozumiem”)
# - „wyłącz głos”, „wyłącz dźwięk”, „wyłącz komunikaty”, „nie mów” – wyciszenie (dotąd „Nie rozumiem”, a „nie mów” włączało komunikaty)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    else if(/(wycisz|bez głosu|cisza|milcz)/.test(t)){reply('Dobrze, wyciszam wszystkie komunikaty');setSndMode('off',1)}""",
    """    else if(/(wycisz|bez głosu|cisza|milcz|nie mów|nie mow|(wyłącz|wylacz) (głos|glos|dźwięk|dzwiek|komunikat|mow|mów))/.test(t)){reply('Dobrze, wyciszam wszystkie komunikaty');setSndMode('off',1)}   // Wersja 318: także „wyłącz głos”, „nie mów\"""")
rep("""    else if(/(tryb\\S* nocn|nocny tryb|włącz noc|wlacz noc|^noc$|^nocny$|ciemn\\S* (tryb|motyw|map))/.test(t)){""",
    """    else if(/(wyłącz|wylacz)\\s+(tryb\\S*\\s+)?(noc|ciemn)/.test(t)){if(night)$('night').click();reply('Tryb dzienny')}   // Wersja 318: „wyłącz tryb nocny” włączało dotąd tryb nocny
    else if(/(wyłącz|wylacz)\\s+(tryb\\S*\\s+)?(dzie|jasn)/.test(t)){if(!night)$('night').click();reply('Tryb nocny')}
    else if(/(tryb\\S* nocn|tryb\\S* ciemn|nocny tryb|włącz noc|wlacz noc|^noc$|^nocny$|ciemn\\S* (tryb|motyw|map))/.test(t)){""")
rep("""    else if(/(tryb\\S* dzienn|dzienny tryb|włącz dzie[nń]|wlacz dzien|^dzie[nń]$|^dzienny$|jasn\\S* (tryb|motyw|map))/.test(t)){""",
    """    else if(/(tryb\\S* dzienn|tryb\\S* jasn|dzienny tryb|włącz dzie[nń]|wlacz dzien|^dzie[nń]$|^dzienny$|jasn\\S* (tryb|motyw|map))/.test(t)){""")
rep('<span id="ver">wersja 317<','<span id="ver">wersja 318<')
open(dst,'w').write(s);print('zapisano',dst)
