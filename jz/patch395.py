# Wersja 395: „Jedź” przy wpisanym, ale niewybranym z podpowiedzi adresie (cel, start, przystanek) – aplikacja sama go wyszukuje i bierze
# pierwszy wynik (własne miejsca najpierw), zamiast błędu „wybierz … z podpowiedzi”; gdy nic nie znajdzie – „nie znaleziono „…” – popraw cel”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  try{
    if(!F.to.pt)throw new Error('wybierz cel z podpowiedzi');""","""  try{
    for(const k of ['to','from','via','via2','via3']){const f=F[k],q=f.el.value.trim();   // Wersja 395: wpisany adres bez wybranej podpowiedzi – pierwszy wynik wyszukiwania
      if(!q||f.pt||q.length<3)continue;
      info('Szukam: '+q.slice(0,40)+'…');let l=null,er=null;try{l=sugMerge(locSug(q),await geocode(q))}catch(e){er=e;l=locSug(q)}
      if(!l.length){if(er)throw er;throw new Error('nie znaleziono „'+q.slice(0,40)+'” – popraw '+({to:'cel',from:'start'}[k]||'przystanek'))}
      f.el.value=l[0].label;f.pt={lat:l[0].lat,lon:l[0].lon,label:l[0].label};$('sug').innerHTML='';clearTimeout(sugTimer);sugTok++}
    if(!F.to.pt)throw new Error('wybierz cel z podpowiedzi');""")
rep('<span id="ver">wersja 394<','<span id="ver">wersja 395<')
open(dst,'w').write(s);print('zapisano',dst)
