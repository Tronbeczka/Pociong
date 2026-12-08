# Wersja 223: ostre zdjęcia (wysoka rozdzielczość) nie znikają po ruszeniu mapy, zmianie przybliżenia ani w szybkiej jeździe – wczytane kafelki są rysowane dalej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)

rep("const img=new Image();img.crossOrigin='anonymous';o={img,st:0,t:Date.now(),u:now,dead:false,hr:1,m:null};ORTO.set(k,o);HR.n++;",
    "const img=new Image();img.crossOrigin='anonymous';o={img,st:0,t:Date.now(),u:now,dead:false,hr:1,m:null,z,r,c};ORTO.set(k,o);HR.n++;")
a=s.index("function hrPlan(cam,s,S,kx,sh,kN){")
b=s.index("// ================= Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK z Geoportalu) jako tło mapy")
NEW=open('/tmp/hrplan223.js').read()
s=s[:a]+NEW+s[b:]
rep("var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null};","var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null,lz:0,on:false};")
rep("  for(let i=0;i<a.length&&nh>36;i++)if(a[i][1].hr&&ORTO.has(a[i][0])){drop(i);nh--}","  for(let i=0;i<a.length&&nh>40;i++)if(a[i][1].hr&&ORTO.has(a[i][0])){drop(i);nh--}")
rep("  if(ORTO.size>300||HR.n>44)ortoTrim();","  if(ORTO.size>300||HR.n>48)ortoTrim();")
rep("function ortoTrim(){   // najdawniej używane kafelki wyrzucamy (wczytywane – przerywamy); Wersja 221: kafelków wysokiej rozdzielczości (512 px) najwyżej 36",
    "function ortoTrim(){   // najdawniej używane kafelki wyrzucamy (wczytywane – przerywamy); kafelków wysokiej rozdzielczości (512 px) najwyżej 40 (rysowane właśnie – najświeższe, zostają)")
rep('<span id="ver">wersja 222<','<span id="ver">wersja 223<')
open(dst,'w').write(s);print('zapisano',dst)
