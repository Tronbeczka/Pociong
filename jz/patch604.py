# Wersja 604: zgłoszenie problemu w aplikacji (⚠ → „Problem w aplikacji”, głos „zgłoś błąd”) zawiera też wynik „Sprawdź telefon przed jazdą”
# (każdy punkt: stan i opis) – przy zgłoszeniu od razu widać, czy telefon miał np. wyłączoną dokładną lokalizację, odmówił blokady ekranu albo
# nie miał rozkładu. Nic nie jest wysyłane samo – zgłoszenie zostaje na telefonie, jak dotąd.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    errors:(typeof errLog!=='undefined'?errLog.slice(-8).map(e=>({t:e.t,s:e.s,m:String(e.m).slice(0,200)})):[])};\n}\n",
    "    errors:(typeof errLog!=='undefined'?errLog.slice(-8).map(e=>({t:e.t,s:e.s,m:String(e.m).slice(0,200)})):[]),\n"
    "    check:(()=>{try{return chkItems('').map(x=>({k:x.k,st:x.st,d:String(x.d).slice(0,200)}))}catch(e){return null}})()};   /* Wersja 604: wynik „Sprawdź telefon przed jazdą” */\n}\n")
rep('<span id="ver">wersja 603<','<span id="ver">wersja 604<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
