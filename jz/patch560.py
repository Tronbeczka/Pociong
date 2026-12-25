# Wersja 560: Osiągnięcia na szerokim ekranie (telefon poziomo, tablet) – karta „Wyzwania dnia” wyrównana z resztą (dotąd przyklejona
# do lewej: margines wpisany w kodzie wygrywał z wyśrodkowaniem w arkuszu stylów)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("if(!el){el=document.createElement('div');el.id='achCh';el.style.cssText='margin:12px 0;line-height:1.5';",
    "if(!el){el=document.createElement('div');el.id='achCh';el.style.cssText='line-height:1.5';   /* Wersja 560: margines z arkusza (wyśrodkowanie jak reszta kart) */\n    ")
rep('<span id="ver">wersja 559<','<span id="ver">wersja 560<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
