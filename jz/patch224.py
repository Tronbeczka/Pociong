# Wersja 224: ostra ortofotomapa (wysoka rozdzielczość) jest podkładem całej mapy – zwykłe zdjęcia tylko tam, gdzie ostrych nie ma
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
a=s.index("function hrPlan(cam,s,S,kx,sh,kN){")
b=s.index("// ================= Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK z Geoportalu) jako tło mapy")
s=s[:a]+open('/tmp/hrplan224.js').read()+s[b:]
# poziomy 8–13 (grubsze – warstwa bazowa i okno przy oddaleniu); ScaleDenominator z GetCapabilities usługi HighResolution
rep("var HR_RES={14:944.9423660714286*.00028,15:472.4711830357143*.00028,16:236.23559151785716*.00028},HR_E0=1e5,HR_N0=85e4;",
    "var HR_RES={8:94494.23660714286*.00028,9:47247.11830357143*.00028,10:23623.559151785714*.00028,11:9449.423660714287*.00028,12:4724.711830357143*.00028,13:1889.8847321428573*.00028,14:944.9423660714286*.00028,15:472.4711830357143*.00028,16:236.23559151785716*.00028},HR_E0=1e5,HR_N0=85e4;")
# maska: puste miejsce poszerzone o 2 komórki (z powrotem do granicy zdjęcia i o komórkę mieszanych pikseli na granicy) – bez białego paska na granicy zdjęć
rep("""  if(nb===0)return {b:false,m:null};
  if(nb>=C*C-4)return {b:true,m:null};
  const P=new Path2D(),cs=512/C;
  for(let y=0;y<C;y++){let x=0;while(x<C){while(x<C&&bl[y*C+x])x++;const x0=x;while(x<C&&!bl[y*C+x])x++;if(x>x0)P.rect(x0*cs,y*cs,(x-x0)*cs,cs)}}""",
"""  if(nb===0)return {b:false,m:null};
  const bk=new Uint8Array(C*C);let nk=0;   // Wersja 224: pusty obszar poszerzony o 2 komórki: z powrotem do granicy zdjęcia i o komórkę mieszanych (częściowo białych) pikseli na granicy – bez białego paska
  for(let y=0;y<C;y++)for(let x=0;x<C;x++){let f=0;for(let v=-2;v<=2&&!f;v++){const Y=y+v;if(Y<0||Y>=C)continue;for(let u=-2;u<=2;u++){const X=x+u;if(X>=0&&X<C&&bl[Y*C+X]){f=1;break}}}if(f){bk[y*C+x]=1;nk++}}
  if(nk>=C*C-4)return {b:true,m:null};
  const P=new Path2D(),cs=512/C;
  for(let y=0;y<C;y++){let x=0;while(x<C){while(x<C&&bk[y*C+x])x++;const x0=x;while(x<C&&!bk[y*C+x])x++;if(x>x0)P.rect(x0*cs,y*cs,(x-x0)*cs,cs)}}""")
# ponowna próba po błędzie (rt) i czas pierwszego zapytania (t0)
rep("  if(o){if(o.st===2&&load&&Date.now()-o.t>45000){ORTO.delete(k);o=null}else{o.u=now;return o}}\n  if(!load||HR.mode<0)return null;\n  const img=new Image();img.crossOrigin='anonymous';o={img,st:0,t:Date.now(),u:now,dead:false,hr:1,m:null,z,r,c};ORTO.set(k,o);HR.n++;",
    "  let rt=0;if(o){if(o.st===2&&load&&Date.now()-o.t>45000){ORTO.delete(k);o=null;rt=1}else{o.u=now;return o}}\n  if(!load||HR.mode<0)return null;\n  if(!HR.t0)HR.t0=Date.now();\n  const img=new Image();img.crossOrigin='anonymous';o={img,st:0,t:Date.now(),u:now,dead:false,hr:1,m:null,z,r,c,rt};ORTO.set(k,o);HR.n++;")
# zwykłe zdjęcia: tylko tam, gdzie nie ma ostrych; gdzie ostre się wczytują – czekamy (nie zamawiamy, nie rysujemy)
rep("""      if(HP.st){const s1=HP.st(n0,w0),s2=HP.st(n0,w1),s3=HP.st(n1,w0),s4=HP.st(n1,w1);   // Wersja 221: zwykły kafelek pod zdjęciami wysokiej rozdzielczości
        if(s1===2&&s2===2&&s3===2&&s4===2){if(!fine)okN++;continue}   // w całości pod pełnymi – niepotrzebny (miejsce i tak pokryte)
        if(fine&&(s1===1||s2===1||s3===1||s4===1)){const o=ortoTile(z,x,y,false);if(o&&o.st===1)L.push({img:o.img,sx:0,sy:0,sw:256,sh:256,dx,dy,dw,dh});continue}}   // tamte jeszcze się wczytują – zamówimy go dopiero, gdy okażą się puste""",
"""      if(HP.st){const s1=HP.st(n0,w0),s2=HP.st(n0,w1),s3=HP.st(n1,w0),s4=HP.st(n1,w1);   // Wersja 224: zwykłe zdjęcia tylko tam, gdzie nie ma ostrych
        if(s1===2&&s2===2&&s3===2&&s4===2){if(!fine)okN++;continue}   // w całości pod pełnymi ostrymi – niepotrzebny
        if(s1&&s2&&s3&&s4){if(!fine)full=false;continue}}   // ostre się wczytują – zwykłego nie zamawiamy i nie rysujemy (pod spodem mapa)""")
# licznik błędów zdjęć wysokiej rozdzielczości (bez żadnego udanego – nie czekamy na nie)
rep("    else{o.st=q.b?3:1;o.m=q.m;if(HR.mode===0)HR.mode=1}","    else{o.st=q.b?3:1;o.m=q.m;HR.errN=0;if(HR.mode===0)HR.mode=1}")
rep("  img.onerror=()=>{if(o.dead)return;o.st=2;o.t=Date.now();\n","  img.onerror=()=>{if(o.dead)return;o.st=2;o.t=Date.now();HR.errN=(HR.errN||0)+1;\n")
# pamięć kafelków wysokiej rozdzielczości: najwyżej 48 (bazowe 16 + okno 16 + wcześniejsze)
rep("  for(let i=0;i<a.length&&nh>40;i++)if(a[i][1].hr&&ORTO.has(a[i][0])){drop(i);nh--}","  for(let i=0;i<a.length&&nh>48;i++)if(a[i][1].hr&&ORTO.has(a[i][0])){drop(i);nh--}")
rep("  if(ORTO.size>300||HR.n>48)ortoTrim();","  if(ORTO.size>300||HR.n>56)ortoTrim();")
rep("kafelków wysokiej rozdzielczości (512 px) najwyżej 40 (rysowane właśnie – najświeższe, zostają)","kafelków wysokiej rozdzielczości (512 px) najwyżej 48 (rysowane właśnie – najświeższe, zostają)")
rep("var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null,lz:0,on:false};","var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null,lz:0,on:false,errN:0,t0:0};")
# opis w ustawieniach
rep("'Ostre zdjęcia (piksel 5–10 cm) są używane przy aucie tam, gdzie Geoportal je ma – zwykle w miastach.'","'Ostre zdjęcia (piksel 5–10 cm) są podkładem mapy wszędzie, gdzie Geoportal je ma – zwykle w miastach; gdzie ich nie ma – zwykłe zdjęcia.'")
rep('<span id="ver">wersja 223<','<span id="ver">wersja 224<')
open(dst,'w').write(s);print('zapisano',dst)
