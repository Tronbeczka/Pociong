# Wersja 462: zapowiedź na początku jazdy („Na trasie są 3 przejazdy kolejowe… Pierwszy za 1,6 kilometra.”) – gdy według rozkładu przy którymś
# przejeździe może być wtedy pociąg (jak „możliwe czekanie” na liście „Przed nami”): „Według rozkładu możliwe czekanie na przejeździe za 4,5
# kilometra.” (przy pierwszym – „…już na pierwszym.”, przy jedynym – „Według rozkładu możliwe czekanie.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  chatUntil=Date.now()+7000;   // ostrzeżenie (pociąg, przejazd, manewr) przerywa zapowiedź od razu
  speak(vbose==='short'?plN(n,'przejazd kolejowy','przejazdy kolejowe','przejazdów kolejowych')+' na trasie.':t,catVol('Train'))}""",
"""  let w='';if(vbose!=='short')for(let i=0;i<Math.min(14,n);i++){let f=null;try{f=slXInfo(L[i].c,L[i].d+al)}catch(e){}   /* Wersja 462: możliwe czekanie wg rozkładu */
    if(f&&f.ft){w=n===1?' Według rozkładu możliwe czekanie.':i===0?' Według rozkładu możliwe czekanie już na pierwszym.':' Według rozkładu możliwe czekanie na przejeździe za '+kmSay(L[i].d,100)+'.';break}}
  chatUntil=Date.now()+(w?10000:7000);   // ostrzeżenie (pociąg, przejazd, manewr) przerywa zapowiedź od razu
  speak(vbose==='short'?plN(n,'przejazd kolejowy','przejazdy kolejowe','przejazdów kolejowych')+' na trasie.':t+w,catVol('Train'))}""")
rep('<span id="ver">wersja 461<','<span id="ver">wersja 462<')
open(dst,'w').write(s);print('zapisano',dst)
