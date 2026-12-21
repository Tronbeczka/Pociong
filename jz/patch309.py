# Wersja 309: komunikaty aplikacji bez czasowników w rodzaju męskim („Zapisałem”, „Nie znalazłem”, „Wyznaczyłem”) – głos syntezatora bywa kobiecy,
# a „Zapisałem” wypowiadane kobiecym głosem brzmi dziwnie: „Zapisano miejsce parkowania”, „Nie znaleziono takiego miejsca”, „Znaleziono szybszą trasę”,
# „Wyznaczono objazd”, „Adres domu nie jest zapisany”, „Mapa uproszczona – … wyłączono budynki 3D …” (dalszy ciąg wersji 292)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""if(!pl){reply('Nie zapisałem adresu '+nm+'. Zapisz go w planerze trasy.');return}""","""if(!pl){reply('Adres '+nm+' nie jest zapisany. Zapisz go w planerze trasy.');return}""")
rep("""if(!P){reply('Nie zapisałem miejsca parkowania')}""","""if(!P){reply('Brak zapisanego miejsca parkowania')}""")
rep("""say('nodetour','Nie znalazłem objazdu. Proszę uważać przy przejeździe.',[60])""","""say('nodetour','Nie znaleziono objazdu. Proszę uważać przy przejeździe.',[60])""")
rep("""reply('Nie znalazłem takiego miejsca')""","""reply('Nie znaleziono takiego miejsca')""",2)
rep("""evToast('Uprościłem mapę','Rysowanie było zbyt wolne – wyłączyłem budynki 3D i efekty trasy, żeby jazda była płynna.',null,7000)""",
    """evToast('Mapa uproszczona','Rysowanie było zbyt wolne – wyłączono budynki 3D i efekty trasy, żeby jazda była płynna.',null,7000)""")
rep("""(a przy bardzo wolnym działa jeszcze „Uprościłem mapę”)""","""(a przy bardzo wolnym działa jeszcze „Mapa uproszczona”)""")
rep("""say('detoured','Wyznaczyłem objazd. Proszę jechać nową trasą.',[60])""","""say('detoured','Wyznaczono objazd. Proszę jechać nową trasą.',[60])""")
rep("""reply('Zapisałem miejsce parkowania')""","""reply('Zapisano miejsce parkowania')""")
rep("""reply('Zapisałem zgłoszenie problemu')""","""reply('Zapisano zgłoszenie problemu')""")
rep("""say('faster','Znalazłem szybszą trasę. Zaoszczędzimy około '""","""say('faster','Znaleziono szybszą trasę. Zaoszczędzimy około '""")
rep('<span id="ver">wersja 308<','<span id="ver">wersja 309<')
open(dst,'w').write(s);print('zapisano',dst)
