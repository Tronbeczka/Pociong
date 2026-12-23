# Wersja 450: ustawienia → „Głos i dźwięk” – przełącznik „Na początku jazdy: ile przejazdów na trasie” (zapowiedź z wersji 445; domyślnie
# włączony, zapamiętany na urządzeniu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <label style="font-size:.9rem"><input type="checkbox" id="vcRoad" checked> Głos: znaki, korki, limity</label>""","""  <label style="font-size:.9rem"><input type="checkbox" id="vcRoad" checked> Głos: znaki, korki, limity</label>
  <label style="font-size:.9rem"><input type="checkbox" id="xSumOn" checked> Na początku jazdy: ile przejazdów na trasie</label>""")
rep("""  mv('snd',['sndmode','vsel','vtest','atest','vhelp','vmode','vbose','sndsel','volTrain','volNav','volRoad','vcTrain','vcNav','vcRoad','sigsnd','alarmOn']);""",
"""  mv('snd',['sndmode','vsel','vtest','atest','vhelp','vmode','vbose','sndsel','volTrain','volNav','volRoad','vcTrain','vcNav','vcRoad','xSumOn','sigsnd','alarmOn']);   // 450: xSumOn""")
rep(""" ['mopOn',()=>{}],['pkOn',()=>{}],['crOn',()=>{try{crVis()}catch(e){}}]].forEach""",""" ['mopOn',()=>{}],['pkOn',()=>{}],['crOn',()=>{try{crVis()}catch(e){}}],['xSumOn',()=>{}]].forEach""")
rep("""  if(!L.length||vcOff.Train||vbose==='beep'||bannerLv!=='ok')return;""","""  if(!L.length||vcOff.Train||vbose==='beep'||bannerLv!=='ok'||!featOn('xSumOn'))return;   // 450: przełącznik w ustawieniach""")
rep("""const SYN={ekspor:'kopi',""","""const SYN={zapowied:'poczatku',ekspor:'kopi',""")   # „zapowiedź przejazdów” w szukaniu w ustawieniach
rep('<span id="ver">wersja 449<','<span id="ver">wersja 450<')
open(dst,'w').write(s);print('zapisano',dst)
