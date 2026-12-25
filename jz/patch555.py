# Wersja 555: biblioteki wbudowane w aplikację – mapa (Leaflet 1.9.4) i rozpakowywanie rozkładu jazdy (fflate 0.8.2) nie są już pobierane
# z cdnjs i jsdelivr: gdy te serwery są niedostępne (zablokowane w sieci, pierwsze uruchomienie przy słabym zasięgu), aplikacja dotąd w ogóle
# się nie uruchamiała („L is not defined” – pusta mapa, nic nie działało), a rozkład jazdy nie dawał się rozpakować; teraz działa,
# a przy starcie są 3 połączenia z zewnątrz mniej (także bez „preconnect” do cdnjs). Pliki bibliotek i licencje: jz/lib/
# (te same pliki, z których korzystały testy; sha256 w README gałęzi testy)
import sys,os
src,dst=sys.argv[1],sys.argv[2]
LIB=os.environ.get('LIB555',os.path.join(os.path.dirname(os.path.abspath(__file__)),'lib'))
if not os.path.isdir(LIB):LIB='/tmp/lib555'
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
def rd(n):return open(os.path.join(LIB,n),encoding='utf-8').read().replace('\r\n','\n').rstrip()
lj=rd('leaflet-1.9.4.min.js');assert lj.endswith('\n//# sourceMappingURL=leaflet.js.map');lj=lj[:-len('\n//# sourceMappingURL=leaflet.js.map')]
lc=rd('leaflet-1.9.4.css');ff=rd('fflate-0.8.2.umd.js');ll=rd('LICENSE-leaflet.txt');lf=rd('LICENSE-fflate.txt')
assert lj.startswith('/* @preserve\n * Leaflet 1.9.4') and 'BSD 2-Clause' in ll and 'MIT License' in lf
for x in (lj,lc,ff,ll,lf):
    for bad in ('</script','<!--','</style','<script'):assert bad not in x.lower(),bad
for x in (ll,lf):assert '*/' not in x
rep('<link rel="preconnect" href="https://cdnjs.cloudflare.com">\n','')
rep('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media=\'all\'">',
    '<style id="leafletCss">/* Wersja 555: Leaflet 1.9.4 – arkusz wbudowany, bez pobierania z cdnjs. Licencja Leaflet:\n'+ll+'\n*/\n'+lc+'\n</style>')
rep('<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>',
    '<script>/* Wersja 555: Leaflet 1.9.4 wbudowany – bez pobierania z cdnjs (mapa działa także wtedy, gdy cdnjs jest niedostępny). Licencja Leaflet:\n'+ll+'\n*/\n'+lj+'\n</script>')
rep('<script async src="https://cdn.jsdelivr.net/npm/fflate@0.8.2/umd/index.js"></script>',
    '<script>/* Wersja 555: fflate 0.8.2 (rozpakowywanie rozkładu jazdy) wbudowany – bez pobierania z jsdelivr; https://github.com/101arrowz/fflate. Licencja fflate:\n'+lf+'\n*/\n'+ff+'\n</script>')
rep('<span id="ver">wersja 554<','<span id="ver">wersja 555<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
