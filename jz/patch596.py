# Wersja 596: tylko przybliżona lokalizacja (np. telefon z wyłączoną „dokładną lokalizacją” dla przeglądarki – dokładność rzędu kilometrów):
# po 30 s takich odczytów komunikat (raz na uruchomienie), że ostrzeżenia nie zadziałają, i jak włączyć dokładną lokalizację (iPhone / Android);
# w „Sprawdź telefon przed jazdą” – ostrzeżenie z tą samą radą zamiast „pod gołym niebem będzie lepiej” (pod niebem nic się nie zmieni).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("var gpsAt=0,gpsVisAt=Date.now(),gpsErrCb=null,gpsRaw=null;",
    "var gpsAt=0,gpsVisAt=Date.now(),gpsErrCb=null,gpsRaw=null,gpsCoarseSince=0,gpsCoarseSaid=false;")   # 596: od kiedy same odczyty przybliżone (≥ 1 km), czy komunikat już był
rep("  if(acc>60)gpsRaw={t:Date.now(),acc};   /* Wersja 584: ostatni niedokładny odczyt z telefonu (odrzucany niżej) – czas i dokładność */\n",
    "  if(acc>60)gpsRaw={t:Date.now(),acc};   /* Wersja 584: ostatni niedokładny odczyt z telefonu (odrzucany niżej) – czas i dokładność */\n"
    "  if(acc>=1000){if(!gpsCoarseSince)gpsCoarseSince=Date.now();else if(Date.now()-gpsCoarseSince>30000)try{gpsCoarseNote(acc)}catch(e){}}else gpsCoarseSince=0;   /* Wersja 596 */\n")
rep("function onPos(g){if(window.gpsErr)",
    "function preciseHow(){   /* Wersja 596: jak włączyć dokładną lokalizację */\n"
    "  return isIOS()?'Ustawienia → Prywatność i ochrona → Usługi lokalizacji → Witryny Safari → włącz „Dokładna lokalizacja”.':'w ustawieniach telefonu: Lokalizacja → uprawnienia aplikacji → przeglądarka (np. Chrome) → włącz dokładną lokalizację.';\n"
    "}\n"
    "function gpsCoarseNote(acc){   /* Wersja 596: same odczyty przybliżone przez 30 s – raz na uruchomienie */\n"
    "  if(gpsCoarseSaid||demo)return;gpsCoarseSaid=true;\n"
    "  try{bbEv('gps','tylko przybliżona lokalizacja ±'+Math.round(acc)+' m')}catch(e){}\n"
    "  evToast('📍 Tylko przybliżona lokalizacja','Telefon podaje pozycję z dokładnością ok. ±'+fmtKm(acc)+' – ostrzeżenia o przejazdach i pociągach nie zadziałają. Włącz dokładną lokalizację: '+preciseHow(),null,15000);\n"
    "}\n"
    "function onPos(g){if(window.gpsErr)")
rep("    else if(gpsOk&&gpsAt){const age=(now-gpsAt)/1000,acc=Math.round(gpsOk.acc||0);\n      if(age>15)",
    "    else if(gpsOk&&gpsAt&&((gpsRaw&&gpsRaw.t>gpsAt&&now-gpsRaw.t<10000&&gpsRaw.acc>=1000)||(now-gpsAt<=15000&&gpsOk.acc>=1000)))A('gps','gps','warn','Lokalizacja (GPS)','Telefon podaje tylko przybliżoną pozycję (±'+fmtKm(gpsRaw&&gpsRaw.t>gpsAt&&now-gpsRaw.t<10000&&gpsRaw.acc>=1000?gpsRaw.acc:gpsOk.acc)+') – ostrzeżenia nie zadziałają. Włącz dokładną lokalizację: '+preciseHow());   /* Wersja 596 */\n"
    "    else if(gpsOk&&gpsAt){const age=(now-gpsAt)/1000,acc=Math.round(gpsOk.acc||0);\n      if(age>15)")
rep('<span id="ver">wersja 595<','<span id="ver">wersja 596<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
