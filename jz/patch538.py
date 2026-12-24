# Wersja 538: wyszukiwarka – „Zaparkowane auto” z dniem, gdy nie dziś: „· wczoraj 20:40”, „· 21.12 20:40” (dotąd sama godzina – po
# nocy nie było wiadomo, czy to wczorajsze parkowanie); bez czasu zapisu – sama nazwa
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("sp.className='pkCar';sp.textContent='Zaparkowane auto · '+new Date(P.t).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "sp.className='pkCar';sp.textContent='Zaparkowane auto'+(w=>w?' · '+w:'')((()=>{const d=new Date(P.t),n=new Date(),y=new Date(n.getFullYear(),n.getMonth(),n.getDate()-1);if(P.t==null||!isFinite(d.getTime()))return '';const hm=d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});return d.toDateString()===n.toDateString()?hm:d.toDateString()===y.toDateString()?'wczoraj '+hm:d.toLocaleDateString('pl-PL',{day:'numeric',month:'numeric'})+' '+hm})());   /* Wersja 538: dzień, gdy nie dziś */")
rep('<span id="ver">wersja 537<','<span id="ver">wersja 538<')
open(dst,'w').write(s);print('zapisano',dst)
