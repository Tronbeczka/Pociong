# zgodność ze starszym Safari (iOS 15 – iPhone 6s/7): konstrukcje, przy których CAŁY skrypt nie wczytałby się (błąd składni):
# wyrażenia regularne z „lookbehind” (?<= (?<! (Safari 16.4+), flaga /v (Safari 17+), bloki „static {” w klasach (Safari 16.4+)
import sys,re
def cnt(p):
    s=open(p,encoding='utf-8').read()
    m={'lookbehind':len(re.findall(r'\(\?<[=!]',s)),'flaga v':len(re.findall(r'/[dgimsuy]*v[dgimsuy]*\.test\(|/[dgimsuy]*v[dgimsuy]*\)\.',s)),'static {':len(re.findall(r'\bstatic\s*\{',s))}
    return m
a,b=cnt(sys.argv[1]),cnt(sys.argv[2])
bad=[k for k in b if b[k]>a[k]]
print('zgodność (iOS 15):','nowe '+', '.join(f'{k} {a[k]}→{b[k]}' for k in bad) if bad else 'bez nowych zagrożeń')
sys.exit(1 if bad else 0)
