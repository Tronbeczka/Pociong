# Wersja 595: „Sprawdź telefon przed jazdą” – wiersz „Wersja aplikacji”: aktualna (sprawdzona na serwerze) albo „jest nowsza wersja (N)”
# z przyciskiem „Odśwież” – żeby przed jazdą mieć najnowsze poprawki (dotąd propozycja odświeżenia pokazywała się tylko poza jazdą).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    else A('pwa','home','info','Ekran główny','Dodaj aplikację do ekranu głównego – pełny ekran i szybszy start.',$('pwaInst')?['Jak dodać?',()=>$('pwaInst').click()]:null);\n  }catch(e){}\n  return L;\n}\n",
    "    else A('pwa','home','info','Ekran główny','Dodaj aplikację do ekranu głównego – pełny ekran i szybszy start.',$('pwaInst')?['Jak dodać?',()=>$('pwaInst').click()]:null);\n  }catch(e){}\n"
    "  // 11) wersja aplikacji (Wersja 595)\n"
    "  try{if(verNew&&verNew>APPV)A('ver','down','warn','Wersja aplikacji','Jest nowsza wersja ('+verNew+', masz '+APPV+') – odśwież, żeby mieć najnowsze poprawki. Ustawienia i zapisane dane zostaną.',['Odśwież',()=>{try{localStorage.setItem('verAsk',JSON.stringify({v:verNew,at:Date.now()}))}catch(e){}location.reload()}]);\n"
    "    else A('ver','check','ok','Wersja aplikacji','Wersja '+APPV+(window.verOkAt?' – aktualna.':'.'))}catch(e){}\n"
    "  return L;\n}\n")
rep("const j=await r.json(),v=Math.floor(+j.v||0);if(v>APPV)verNew=v}catch(e){return}",
    "const j=await r.json(),v=Math.floor(+j.v||0);if(v>APPV)verNew=v;window.verOkAt=Date.now()}catch(e){return}")   # 595: chwila udanego sprawdzenia
rep('<span id="ver">wersja 594<','<span id="ver">wersja 595<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
