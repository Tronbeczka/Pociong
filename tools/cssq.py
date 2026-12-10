# cssq.py FILE '#id' [...]: reguły CSS (z kontekstem @media) dotyczące selektora; tylko własności położenia
import sys,re
s=open(sys.argv[1]).read()
css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
out=[];stack=[];buf='';i=0
while i<len(css):
    c=css[i]
    if c=='{':
        head=buf.strip();buf=''
        if head.startswith('@'):stack.append(head)
        else:
            j=css.find('}',i);body=css[i+1:j];out.append((' & '.join(stack),head,body));i=j+1;continue
    elif c=='}':
        if stack:stack.pop()
        buf=''
    else:buf+=c
    i+=1
PROPS=sys.argv[2] if len(sys.argv)>2 and sys.argv[2].startswith('props=') else None
props=PROPS[6:].split(',') if PROPS else ['left','right','top','bottom','inset','margin','margin-left','margin-right','margin-bottom','width','max-width','transform','padding','padding-left','padding-right','zoom','position']
sels=[a for a in sys.argv[2:] if not a.startswith('props=')]
for sel in sels:
    print('=====',sel)
    for ctx,head,body in out:
        parts=[p.strip() for p in head.split(',')]
        if not any(re.search(re.escape(sel)+r'(?![\w-])',p) for p in parts):continue
        kv=[x.strip() for x in body.split(';') if x.strip() and x.split(':')[0].strip() in props]
        if not kv:continue
        print('  ',('['+ctx[:60]+'] ') if ctx else '',head[:90],'{',';'.join(kv)[:230],'}')
