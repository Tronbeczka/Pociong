# Wersja 354: polecenia głosowe – rozpoznawanie mowy (szczególnie na iPhonie) dopisuje kropki, przecinki i znaki zapytania („Głośniej.”,
# „Jedź do domu.”, „Gdzie jestem?”); polecenia dokładne („głośniej”, „anuluj”, „zamknij”, „przejazd”) wtedy nie działały, a „domu.” szło do
# wyszukiwarki adresów. Teraz znaki przestankowe są pomijane przy rozpoznawaniu polecenia (myślniki i ukośniki zostają – „Bielsko-Biała”,
# „Długa 5/7”); na ekranie nadal widać dokładnie to, co usłyszała aplikacja
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    let raw=String(txt).trim(),t=raw.toLowerCase();show('„'+raw+'”');   // Wersja 323: na ekranie pisownia z rozpoznawania mowy""",
    """    let raw=String(txt).trim(),t;show('„'+raw+'”');   // Wersja 323: na ekranie pisownia z rozpoznawania mowy
    raw=raw.replace(/[.,!?;:…"„”«»“()\\[\\]]+/g,' ').replace(/\\s+/g,' ').trim();t=raw.toLowerCase();   // Wersja 354: bez znaków przestankowych (ta sama zamiana w obu – pozycje się zgadzają)""")
rep('<span id="ver">wersja 353<','<span id="ver">wersja 354<')
open(dst,'w').write(s);print('zapisano',dst)
