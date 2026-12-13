# Wersja 248: wygląd „Semafor” – tablety i szerokie ekrany (baner, pasek stanu i dolny najwyżej 640 px), kolorowe kafelki nagłówków ustawień. Styl: /tmp/design/v248.css.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v248.css').read()
rep("""/* ===== END Wersja 247 ===== */
</style>""","""/* ===== END Wersja 247 ===== */
"""+css+"""</style>""")
rep("""  SB.insertBefore(home,secs[0]);SB.insertBefore(grpHd,secs[0]);SB.insertBefore(homeOwn,secs[0]);""","""  SB.insertBefore(home,secs[0]);SB.insertBefore(grpHd,secs[0]);SB.insertBefore(homeOwn,secs[0]);
  for(const x of secs){const i=x.querySelector('h3>i'),cc=CATC[x.dataset.cat]||CATC.about;if(i){i.classList.add('sIc');i.style.setProperty('--c1',cc[0]);i.style.setProperty('--c2',cc[1])}}   // Wersja 248: kolor kategorii także w nagłówkach działów""")
rep('<span id="ver">wersja 247<','<span id="ver">wersja 248<')
open(dst,'w').write(s);print('zapisano',dst)
