# Wersja 525: ustawienia otwierają się na początku listy – kod przewinięcia do góry (i ułożenia komunikatu pod nagłówkiem) stał od wersji
# 283 za komentarzem „//” w tej samej linii, więc się nie wykonywał: po ponownym otwarciu lista zostawała przewinięta tam, gdzie ją zostawiono
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""$('settings').classList.add('open');   // Wersja 283: świeże otwarcie – bez starego szukania$('settings').querySelector('.sBody').scrollTop=0;try{evPlace()}catch(e){}""",
    """$('settings').classList.add('open');   /* Wersja 283: świeże otwarcie – bez starego szukania */
  {const sb=$('settings').querySelector('.sBody');if(sb)sb.scrollTop=0}try{evPlace()}catch(e){}   /* Wersja 525: ta linia stała dotąd za komentarzem „//” – lista zostawała przewinięta */""")
rep('<span id="ver">wersja 524<','<span id="ver">wersja 525<')
open(dst,'w').write(s);print('zapisano',dst)
