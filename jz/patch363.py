# Wersja 363: „znajdź …” / „szukaj …” głosem – „znajdź nocleg”, „znajdź restaurację”, „poszukaj pizzerii”, „szukaj bankomatu” – najbliższe takie
# miejsce (jak „gdzie jest najbliższa …”); dotąd „Nie rozumiem”. Odmiana: „restaurację” → „restauracja”, „pizzerii”/„bankomatu” – szukane jak powiedziane
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""(?:najbliższ\\S*|najblizsz\\S*|jakaś|jakas|jakiś|jakis|jakieś|jakies)\\s+(.{3,40})$/))||(m=t.match(/^(restauracja|""",
    """(?:najbliższ\\S*|najblizsz\\S*|jakaś|jakas|jakiś|jakis|jakieś|jakies)\\s+(.{3,40})$/))||(m=t.match(/^(?:znajdź|znajdz|szukaj|wyszukaj|poszukaj)\\s+(?:mi\\s+)?(?:(?:najbliższ\\S*|najblizsz\\S*|jakąś|jakas|jakaś|jakiś|jakis|jakieś|jakies)\\s+)?(.{3,40})$/))||(m=t.match(/^(restauracja|""")
rep("""      const q={jedzenie:'restauracja',kawa:'kawiarnia',nocleg:'hotel'}[m[1]]||m[1];reply(await nearVoice(q))}""",
    """      let q={jedzenie:'restauracja','coś do jedzenia':'restauracja','cos do jedzenia':'restauracja',kawa:'kawiarnia','kawę':'kawiarnia',kawe:'kawiarnia',nocleg:'hotel',noclegi:'hotel','miejsce na nocleg':'hotel'}[m[1]]||m[1];
      if(/^[a-ząćęłńóśźż]{4,}ę$/.test(q))q=q.slice(0,-1)+'a';   // Wersja 363: „restaurację” → „restauracja”, „kawiarnię” → „kawiarnia”
      reply(await nearVoice(q))}""")
rep('<span id="ver">wersja 362<','<span id="ver">wersja 363<')
open(dst,'w').write(s);print('zapisano',dst)
