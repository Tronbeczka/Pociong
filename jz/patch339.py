# Wersja 339: komunikaty z podpowiedzią, co zrobić – „Brak pozycji GPS” (+ „Włącz lokalizację w telefonie i poczekaj chwilę na sygnał.”),
# „Najpierw wyznacz trasę” (+ „Dotknij przycisku „Wyznacz trasę” na mapie i wybierz cel.”), „Nie zapisano jeszcze miejsca parkowania”
# (+ „Po zaparkowaniu dotknij „Zapamiętaj miejsce parkowania” albo powiedz „zapamiętaj parking”.”); dotąd sam tytuł;
# „jak szybko jadę?” przy odczycie GPS starszym niż 20 s – „Nie mam aktualnej pozycji GPS.” (dotąd dawna prędkość)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""note('Brak pozycji GPS');return}""","""note('Brak pozycji GPS','Włącz lokalizację w telefonie i poczekaj chwilę na sygnał.');return}""",2)
rep("""note('Najpierw wyznacz trasę');return}""","""note('Najpierw wyznacz trasę','Dotknij przycisku „Wyznacz trasę” na mapie i wybierz cel.');return}""",2)
rep("""note('Nie zapisano jeszcze miejsca parkowania');return}""","""note('Nie zapisano jeszcze miejsca parkowania','Po zaparkowaniu dotknij „Zapamiętaj miejsce parkowania” albo powiedz „zapamiętaj parking”.');return}""")
# „jak szybko jadę?” przy starym odczycie GPS (np. sygnał stracony kilka minut temu) podawało dawną prędkość
rep("""  const p=typeof gpsOk!=='undefined'&&gpsOk;if(!p)return 'Nie mam jeszcze pozycji GPS.';""",
    """  const p=typeof gpsOk!=='undefined'&&gpsOk;if(!p)return 'Nie mam jeszcze pozycji GPS.';if(Date.now()-p.t>20000)return 'Nie mam aktualnej pozycji GPS.';   // Wersja 339""")
rep('<span id="ver">wersja 338<','<span id="ver">wersja 339<')
open(dst,'w').write(s);print('zapisano',dst)
