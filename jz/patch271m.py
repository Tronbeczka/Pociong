# Wersja 271 (manifest): skróty ikony aplikacji – Do domu, Do pracy, Szukaj, Zaparkowane auto (ikony w ikony/sk-*.png z icons271.py)
import sys,json
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
a='''  "share_target": {"action": "./", "method": "GET", "params": {"title": "title", "text": "text", "url": "url"}},
'''
assert s.count(a)==1
def sk(name,short,go,ic):
    return ('    {"name": "'+name+'", "short_name": "'+short+'", "url": "./?go='+go+'", "icons": [{"src": "ikony/sk-'+ic+'.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, '
            '{"src": "ikony/sk-'+ic+'-m.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"}]}')
b=a+'''  "shortcuts": [
'''+',\n'.join([sk('Jedź do domu','Do domu','dom','dom'),sk('Jedź do pracy','Do pracy','praca','praca'),sk('Szukaj miejsca','Szukaj','szukaj','szukaj'),sk('Zaparkowane auto','Auto','auto','auto')])+'''
  ],
'''
s=s.replace(a,b)
j=json.loads(s);assert len(j['shortcuts'])==4
open(dst,'w').write(s);print('zapisano',dst)
