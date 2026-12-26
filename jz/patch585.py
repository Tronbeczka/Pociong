# Wersja 585: przy napisie o utracie lub słabym sygnale GPS przycisk „Spróbuj ponownie” w wyjaśnieniu (dotknięcie napisu u góry) uruchamia też
# śledzenie pozycji od nowa (jak samoczynnie po powrocie do aplikacji – 579); wyjaśnienie mówi o tym jednym zdaniem. Dotąd przycisk ponawiał tylko
# pobieranie danych o pociągach.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("W tym czasie ostrzeżenia mogą się spóźniać albo nie pojawić.');   /* Wersja 575 */",
    "W tym czasie ostrzeżenia mogą się spóźniać albo nie pojawić. „Spróbuj ponownie” uruchamia śledzenie pozycji od nowa.');   /* Wersja 575; 585: ostatnie zdanie */")
rep("W tym czasie ostrzeżenia mogą się spóźniać.');   /* Wersja 584 */",
    "W tym czasie ostrzeżenia mogą się spóźniać. „Spróbuj ponownie” uruchamia śledzenie pozycji od nowa.');   /* Wersja 584; 585: ostatnie zdanie */")
rep("    liveRetry();if(!gtfs&&!gKey&&!ttBusy&&!demo)loadTimetable(false)}\n",
    "    liveRetry();if(!gtfs&&!gKey&&!ttBusy&&!demo)loadTimetable(false);\n"
    "    if(/sygnał(u)? GPS/.test(tx))try{gpsRewatch()}catch(e){}}   /* Wersja 585: napis o GPS – śledzenie pozycji od nowa */\n")
rep('<span id="ver">wersja 584<','<span id="ver">wersja 585<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
