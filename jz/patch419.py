# Wersja 419: starsze przeglądarki bez jednostki „dvh” (np. Chrome przed 108, Safari przed 15.4) – okno wyszukiwarki i okienka komunikatów
# mają zapasową wysokość w „vh”, więc też mieszczą się w ekranie i przewijają (dotąd bez ograniczenia wysokości)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""#evToast{top:calc(env(safe-area-inset-top,0px) + 150px);max-height:calc(100dvh - env(safe-area-inset-top,0px) - 170px);overflow:auto}""",
"""#evToast{top:calc(env(safe-area-inset-top,0px) + 150px);max-height:calc(100vh - env(safe-area-inset-top,0px) - 170px);max-height:calc(100dvh - env(safe-area-inset-top,0px) - 170px);overflow:auto}""")
rep("""max-width:520px;max-height:calc(100dvh - 90px)}}""","""max-width:520px;max-height:calc(100vh - 90px);max-height:calc(100dvh - 90px)}}""")
rep("""#srchBox{box-sizing:border-box;max-height:100dvh;overflow-y:auto;overscroll-behavior:contain}""","""#srchBox{box-sizing:border-box;max-height:100vh;max-height:100dvh;overflow-y:auto;overscroll-behavior:contain}""")
rep('<span id="ver">wersja 418<','<span id="ver">wersja 419<')
open(dst,'w').write(s);print('zapisano',dst)
