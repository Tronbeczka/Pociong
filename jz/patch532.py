# Wersja 532: „Więcej opcji” – „jutro” przy godzinie wyjazdu i przyjazdu liczone z kalendarza (dotąd „teraz + 24 h”: w nocy zmiany czasu
# na zimowy, 0:00–1:00, jutrzejsza godzina pokazywała się jako data „26.10”, a w noc zmiany na letni, 23:00–24:00 – tak samo)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()+300000){const day=x=>x.toDateString(),tm=new Date(Date.now()+864e5);",
    "if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()+300000){const day=x=>x.toDateString(),tm=(n=>new Date(n.getFullYear(),n.getMonth(),n.getDate()+1))(new Date());   /* 532: jutro z kalendarza */")
rep("if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()){const day=x=>x.toDateString(),tm=new Date(Date.now()+864e5);",
    "if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()){const day=x=>x.toDateString(),tm=(n=>new Date(n.getFullYear(),n.getMonth(),n.getDate()+1))(new Date());   /* 532 */")
rep('<span id="ver">wersja 531<','<span id="ver">wersja 532<')
open(dst,'w').write(s);print('zapisano',dst)
