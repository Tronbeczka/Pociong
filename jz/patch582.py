# Wersja 582: powód braku danych o ruchu po polsku także wtedy, gdy serwer TomTom zwróci niepoprawne dane (np. stronę HTML zamiast JSON):
# „bez danych o ruchu (serwer TomTom zwrócił niepoprawne dane)” zamiast surowego błędu przeglądarki („Unexpected token '<' … is not valid JSON”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(c>=500)return 'serwer TomTom nie odpowiada';\n",
    "  if(c>=500)return 'serwer TomTom nie odpowiada';\n"
    "  if(/JSON|Unrecognized token/i.test(m))return 'serwer TomTom zwrócił niepoprawne dane';   /* Wersja 582 */\n")
rep('<span id="ver">wersja 581<','<span id="ver">wersja 582<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
