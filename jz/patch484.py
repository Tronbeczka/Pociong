# Wersja 484: zamknięcie planera zaraz po „Enter” (szukanie celu jeszcze trwa) – wynik nie wybiera już celu i nie wyznacza trasy
# przy schowanym planerze (dotąd na mapie zostawał podgląd trasy bez planera i bez przycisku planowania); także „Wstecz”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("$('pickx').onclick=()=>{$('pick').style.display='none';$('sug').innerHTML='';",
    "$('pickx').onclick=()=>{$('pick').style.display='none';$('sug').innerHTML='';clearTimeout(sugTimer);sugTok++;   /* Wersja 484: trwające szukanie (Enter, podpowiedzi) – porzucone */\n")
rep("  geocode(q).then(r=>{if(tok!==sugTok)return;showSug(r,k);const d=first();if(d)pick(d)})",
    "  geocode(q).then(r=>{if(tok!==sugTok||$('pick').style.display==='none')return;showSug(r,k);const d=first();if(d)pick(d)})   /* 484: planer już schowany – bez wyboru */\n ")
rep('<span id="ver">wersja 483<','<span id="ver">wersja 484<')
open(dst,'w').write(s);print('zapisano',dst)
