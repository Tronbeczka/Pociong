# Wersja 412: karty tras – „… km · przyjazd 00:37” z równymi odstępami (godzina przyjazdu w tym samym wierszu tekstu, a nie jako osobny
# element z większą przerwą)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""'<span class="rcs">'+km+(ev?""","""'<span class="rcs"><span>'+km+'</span>'+(ev?""")
rep('<span id="ver">wersja 411<','<span id="ver">wersja 412<')
open(dst,'w').write(s);print('zapisano',dst)
