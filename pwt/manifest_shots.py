# dopisuje zrzuty ekranu do manifest.webmanifest (bogatsze okno instalacji w Chrome na Androidzie) – wstawka tekstowa, reszta pliku bez zmian
import json
p='/home/claude/pociong/manifest.webmanifest'
s=open(p).read()
assert '"screenshots"' not in s
S=[('ekran-jazda','Prowadzenie po trasie z ostrzeżeniami o przejazdach kolejowych'),('ekran-alarm','Ostrzeżenie o nadjeżdżającym pociągu'),('ekran-noc','Jazda nocą')]
blk=',\n  "screenshots": [\n'+',\n'.join('    {"src": "ikony/%s.jpg", "sizes": "780x1688", "type": "image/jpeg", "form_factor": "narrow", "label": "%s"}'%(f,l) for f,l in S)+'\n  ]\n'
i=s.rstrip().rfind('}')
s2=s[:i].rstrip()+blk+'}\n'
json.loads(s2)
open(p,'w').write(s2);print('zapisano',len(S),'zrzuty')
