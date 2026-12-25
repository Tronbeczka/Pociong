import re,sys
s=open(sys.argv[1]).read()
scs=re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)
scs=[x for x in scs if not re.match(r'\s*/\* Wersja \d+: (Leaflet|fflate) [\d.]+',x)]   # biblioteki wbudowane od wersji 555 – nie nasz kod
open(sys.argv[2],'w').write('\n;\n'.join(scs))
