# analiza zrzutu sterty: największe Mapy (tablica skrótów) i ścieżki od korzenia (BFS po krawędziach silnych)
import json,sys,array,collections
S=json.load(open(sys.argv[1]))
m=S['snapshot']['meta'];NF=m['node_fields'];EF=m['edge_fields'];NT=m['node_types'][0];ET=m['edge_types'][0]
nodes=S['nodes'];edges=S['edges'];strs=S['strings']
nfl=len(NF);efl=len(EF)
iT=NF.index('type');iN=NF.index('name');iS=NF.index('self_size');iE=NF.index('edge_count');iI=NF.index('id')
eT=EF.index('type');eN=EF.index('name_or_index');eTo=EF.index('to_node')
N=len(nodes)//nfl
first=array.array('l',[0])*(N+1)
acc=0
for i in range(N):
    first[i]=acc;acc+=nodes[i*nfl+iE]
first[N]=acc
def nname(i):return strs[nodes[i*nfl+iN]]
def ntype(i):return NT[nodes[i*nfl+iT]]
def ename(e):
    t=ET[edges[e+eT]];v=edges[e+eN]
    return strs[v] if t in ('context','property','internal','shortcut','weak') else '['+str(v)+']'
print('węzłów',N,'krawędzi',acc,flush=True)
# rozmiar własny wg nazwy konstruktora
cnt=collections.Counter();sz=collections.Counter()
for i in range(N):
    k=ntype(i)+':'+nname(i)[:40];cnt[k]+=1;sz[k]+=nodes[i*nfl+iS]
print('najwięcej pamięci (własnej):')
for k,v in sz.most_common(25):print('  ',k,cnt[k],round(v/1048576,1),'MB')
# BFS od korzenia (węzeł 0) po krawędziach innych niż słabe
par=array.array('l',[-1])*N;pe=array.array('l',[-1])*N
par[0]=0;q=collections.deque([0])
while q:
    u=q.popleft()
    for e in range(first[u]*efl,first[u+1]*efl,efl):
        if ET[edges[e+eT]] in ('weak','shortcut'):continue
        v=edges[e+eTo]//nfl
        if par[v]==-1:par[v]=u;pe[v]=e;q.append(v)
def path(i):
    out=[]
    while i!=0 and par[i]!=-1 and len(out)<40:
        out.append(ntype(par[i])[:3]+':'+nname(par[i])[:30]+' -['+ename(pe[i])+']->');i=par[i]
    return list(reversed(out))
# Mapy z dużą tablicą skrótów
big=[]
for i in range(N):
    if ntype(i)=='object' and nname(i)=='Map':
        for e in range(first[i]*efl,first[i+1]*efl,efl):
            if ename(e)=='table':
                t=edges[e+eTo]//nfl;s=nodes[t*nfl+iS]
                if s>120000:big.append((s,i))
big.sort(reverse=True)
print('dużych Map:',len(big))
seen=collections.Counter()
for s,i in big[:40]:
    p=path(i);key=' '.join(p[-4:])
    seen[key]+=1
    if seen[key]<=1:print('\nMapa',round(s/1024),'KB:\n   '+'\n   '.join(p[-12:]))
print('\npodsumowanie ścieżek (ostatnie 4 kroki):')
for k,v in seen.most_common(20):print(' ',v,'×',k[:400])
