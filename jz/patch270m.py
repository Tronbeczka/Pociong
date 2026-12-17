# Wersja 270 (manifest): share_target – aplikacja na ekranie głównym Androida pojawia się w menu „Udostępnij” innych aplikacji
import sys,json
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
a='''  "categories": ["navigation", "travel"],
'''
assert s.count(a)==1
s=s.replace(a,a+'''  "share_target": {"action": "./", "method": "GET", "params": {"title": "title", "text": "text", "url": "url"}},
''')
json.loads(s)   # nadal poprawny JSON
open(dst,'w').write(s);print('zapisano',dst)
