# Wersja 521: głos – sama nazwa miejsca („Kraków”), gdy nie ma połączenia z internetem: „Nie mogę teraz wyszukać „Kraków” – brak połączenia
# z internetem.” (dotąd „Nie rozumiem…”, jakby polecenie było złe)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("        let l=null;try{l=await geocode(raw)}catch(e){l=null}\n",
    "        let l=null,nf=false;try{l=await geocode(raw)}catch(e){l=null;nf=true}   // Wersja 521: nf – wyszukiwanie niedostępne (brak sieci)\n        if(nf){reply('Nie mogę teraz wyszukać „'+raw+'” – brak połączenia z internetem.');return}\n")
rep('<span id="ver">wersja 520<','<span id="ver">wersja 521<')
open(dst,'w').write(s);print('zapisano',dst)
