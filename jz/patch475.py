# Wersja 475: tablica przejazdu – „Będziesz tu jutro ok. 00:05” tuż przed północą brzmiało dziwnie (za kilka minut); dzień („jutro”, data) dopisywany
# tylko wtedy, gdy do tej chwili jest co najmniej 6 godzin (np. wyjazd zaplanowany na jutro rano)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(me!=null){const d=new Date(me*1000),n=new Date(),dd=Math.round((new Date(d.getFullYear(),d.getMonth(),d.getDate())-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/864e5);""",
"""  if(me!=null){const d=new Date(me*1000),n=new Date(),dd=me-nowT()<6*3600?0:Math.round((new Date(d.getFullYear(),d.getMonth(),d.getDate())-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/864e5);   // 475: dzień tylko przy ≥ 6 h""")
rep('<span id="ver">wersja 474<','<span id="ver">wersja 475<')
open(dst,'w').write(s);print('zapisano',dst)
