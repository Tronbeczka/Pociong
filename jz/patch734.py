# Wersja 734: planer – przy włączonej jeździe z przyczepą opis trasy mówi, że czas jest dla zestawu („Trasa: 1 h 20 min z przyczepą · 85,3 km …”,
# także „Wybrana trasa: … z przyczepą”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""+'Trasa: '+fmtMin(r.duration/60)+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km'+typicalTxt(a,b,r.duration)""",
    """+'Trasa: '+fmtMin(r.duration/60)+(trlOn()?' z przyczepą':'')+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km'+typicalTxt(a,b,r.duration)""")   # 734
rep("""  $('rinfo').textContent='Wybrana trasa: '+fmtMin(r.duration/60)+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km'+ctryVia(r);   // 697: kraje na trasie""",
    """  $('rinfo').textContent='Wybrana trasa: '+fmtMin(r.duration/60)+(trlOn()?' z przyczepą':'')+' · '+(r.distance/1000).toFixed(1).replace('.',',')+' km'+ctryVia(r);   // 697: kraje na trasie; 734: czas dla zestawu z przyczepą""")
rep('<span id="ver">wersja 733<','<span id="ver">wersja 734<')
open(dst,'w').write(s);print('zapisano',dst)
