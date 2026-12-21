# Wersja 323: polecenia głosowe – na ekranie i w szukaniu pisownia taka, jak rozpoznała ją przeglądarka („Szukam: Sky Tower”, a nie „sky tower”;
# „Nie rozumiem „Zrób mi kawę””); rozpoznawanie poleceń bez zmian (małe litery)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const t=txt.toLowerCase().trim();show('„'+t+'”');""",
    """    const raw=String(txt).trim(),t=raw.toLowerCase();show('„'+raw+'”');   // Wersja 323: na ekranie pisownia z rozpoznawania mowy""")
rep("""      reply('Szukam: '+m[1]);
      let l;try{l=await geocode(m[1])}""","""      const q=raw.length===t.length?raw.slice(raw.length-m[1].length):m[1];   // Wersja 323: nazwa z wielkimi literami („Sky Tower”)
      reply('Szukam: '+q);
      let l;try{l=await geocode(q)}""")
rep("""reply(q);show('Nie rozumiem „'+t+'”.""","""reply(q);show('Nie rozumiem „'+raw+'”.""")
rep('<span id="ver">wersja 322<','<span id="ver">wersja 323<')
open(dst,'w').write(s);print('zapisano',dst)
