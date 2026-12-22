import json,sys,array,collections
S=json.load(open(sys.argv[1]));MARK=sys.argv[2] if len(sys.argv)>2 else 'OldVecMarker'
m=S['snapshot']['meta'];NF=m['node_fields'];EF=m['edge_fields'];NT=m['node_types'][0];ET=m['edge_types'][0]
nodes=S['nodes'];edges=S['edges'];strs=S['strings'];nfl=len(NF);efl=len(EF)
iT=NF.index('type');iN=NF.index('name');iE=NF.index('edge_count');eT=EF.index('type');eN=EF.index('name_or_index');eTo=EF.index('to_node')
N=len(nodes)//nfl;first=array.array('l',[0])*(N+1);acc=0
for i in range(N):first[i]=acc;acc+=nodes[i*nfl+iE]
first[N]=acc
nname=lambda i:strs[nodes[i*nfl+iN]];ntype=lambda i:NT[nodes[i*nfl+iT]]
def ename(e):
    t=ET[edges[e+eT]];v=edges[e+eN]
    return strs[v] if t in ('context','property','internal','shortcut','weak') else '['+str(v)+']'
# odwrotne krawędzie (tylko silne)
rev=collections.defaultdict(list)
for u in range(N):
    for e in range(first[u]*efl,first[u+1]*efl,efl):
        if ET[edges[e+eT]] in ('weak','shortcut'):continue
        rev[edges[e+eTo]//nfl].append((u,e))
marks=[i for i in range(N) if nname(i)==MARK and ntype(i)=='object']
print('znaczników',len(marks))
for mk in marks:
    owners=[(u,e) for (u,e) in rev[mk]]
    print('właściciele znacznika:',[(nname(u)[:30],ename(e)) for u,e in owners][:5])
    for D,_ in [(u,e) for (u,e) in owners if ename(e)=='__mark'][:1]:
        # wszyscy bezpośredni posiadacze D (kto trzyma stare dane)
        hs=rev[D]
        print('bezpośrednio trzymają D (%d):'%len(hs))
        for u,e in hs[:40]:
            print('   ',ntype(u)[:6],nname(u)[:40],'-[',ename(e),']->')
        # najkrótsze ścieżki od korzenia do D (BFS od korzenia)
        par=array.array('l',[-1])*N;pe=array.array('l',[-1])*N;par[0]=0;q=collections.deque([0])
        while q:
            u=q.popleft()
            for e in range(first[u]*efl,first[u+1]*efl,efl):
                if ET[edges[e+eT]] in ('weak','shortcut'):continue
                v=edges[e+eTo]//nfl
                if par[v]==-1:par[v]=u;pe[v]=e;q.append(v)
        for u,e in hs[:12]:
            out=[];i=u
            while i!=0 and par[i]!=-1 and len(out)<30:out.append(ntype(par[i])[:3]+':'+nname(par[i])[:28]+' -['+ename(pe[i])+']->');i=par[i]
            print('  ścieżka do posiadacza',nname(u)[:30],'['+ename(e)+']:\n     '+'\n     '.join(list(reversed(out))[-8:]))
