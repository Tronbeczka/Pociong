# sprawdza, czy komentarz „//” wstawiony w środek linii nie zakomentował dalszego kodu: dla każdej zmienionej linii nowej wersji – jeśli
# po „//” stoi tekst, który w starej wersji był kodem (fragment ≥ 16 znaków z części kodowej starych linii, przed ich „//”), zgłasza
import sys,difflib,re
a=open(sys.argv[1]).read().split('\n');b=open(sys.argv[2]).read().split('\n')
CM=re.compile(r'(?<![:\'"\\/])//')
def code(L):
    m=CM.search(L);return L[:m.start()] if m else L
sm=difflib.SequenceMatcher(None,a,b,autojunk=False);bad=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':continue
    old='\n'.join(code(x) for x in a[i1:i2])
    for j in range(j1,j2):
        L=b[j];m=CM.search(L)
        if not m:continue
        tail=L[m.end():]
        for k in range(0,max(0,len(tail)-16)):
            frag=tail[k:k+16]
            if re.search(r'[;(){}=]',frag) and frag in old and frag.strip():
                print(f'LINIA {j+1}: kod w komentarzu? …{tail[k:k+60]}');bad+=1;break
print('podejrzanych:',bad)
