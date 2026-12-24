# Wersja 534: tablica przejazdu i tablica pociągu – nazwy pociągów i kierunków (z rozkładu jazdy i danych na żywo) wstawiane jako tekst
# (znaki „&”, „<”, „>” zamieniane), tak jak nazwy miejsc w pozostałych oknach; lista głosów – nazwa głosu też jako tekst
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function plN(n,one,few,many){return n+' '+plF(n,one,few,many)}",
    "function plN(n,one,few,many){return n+' '+plF(n,one,few,many)}\n"
    "function hEsc(x){return String(x==null?'':x).replace(/[&<>\"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'})[c])}   /* Wersja 534: tekst z zewnętrznych danych w HTML */")
rep("nm=String(x.name).split(' → ');","nm=String(x.name).split(' → ').map(hEsc);")
rep("    const nm=x.name.split(' → ');\n","    const nm=String(x.name).split(' → ').map(hEsc);   /* 534 */\n")
rep("nowS=nowT(),nm=String(t.id).split(' → ');","nowS=nowT(),nm=String(t.id).split(' → ').map(hEsc);")
rep("""'<option value="'+v.name.replace(/"/g,'&quot;')+'">'+v.name+'</option>'""","""'<option value="'+hEsc(v.name)+'">'+hEsc(v.name)+'</option>'""")
rep('<span id="ver">wersja 533<','<span id="ver">wersja 534<')
open(dst,'w').write(s);print('zapisano',dst)
