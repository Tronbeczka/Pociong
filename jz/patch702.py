# Wersja 702: ramka „Przepisy za granicą” – limit alkoholu w każdym kraju (Czechy, Słowacja, Węgry – 0,0 ‰; Niemcy, Austria, Słowenia, Szwajcaria – 0,5 ‰,
# Litwa – 0,4 ‰, dla początkujących niżej) i różnica czasu (Litwa – o godzinę później niż w Polsce; liczona dla daty wyjazdu z danych stref czasowych
# przeglądarki, więc zgadza się także przy zmianie czasu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function wtIn(k,d){""","""const ALC_C={   // Wersja 702: dopuszczalne stężenie alkoholu we krwi kierowcy (dla początkujących – niżej)
  CZ:'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.',SK:'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.',HU:'0,0 ‰ – nie wolno prowadzić po jakimkolwiek alkoholu.',
  DE:'limit 0,5 ‰ (kierowcy do 21 lat i w okresie próbnym – 0,0 ‰).',AT:'limit 0,5 ‰ (początkujący – 0,1 ‰).',SI:'limit 0,5 ‰ (początkujący – 0,0 ‰).',
  CH:'limit 0,5 ‰ (początkujący – 0,1 ‰).',LT:'limit 0,4 ‰ (początkujący – 0,0 ‰).'};
const CTRY_TZ={LT:'Europe/Vilnius'};   // Wersja 702: kraje ze strefą czasową inną niż w Polsce
function tzMin(z,d){   // przesunięcie strefy z względem UTC (min) w chwili d; null – przeglądarka nie zna strefy
  try{const p={};for(const x of new Intl.DateTimeFormat('en-GB',{timeZone:z,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}).formatToParts(d))p[x.type]=x.value;
    const v=(Date.UTC(+p.year,+p.month-1,+p.day,+p.hour%24,+p.minute)-Math.floor(d.getTime()/60000)*60000)/60000;return isFinite(v)?v:null}catch(e){return null}
}
function tzTx(k,d){   // Wersja 702: „o godzinę później niż w Polsce” albo ''
  const z=CTRY_TZ[k];if(!z||!(d instanceof Date))return '';const a=tzMin(z,d),b=tzMin('Europe/Warsaw',d);if(a==null||b==null)return '';
  const h=Math.round((a-b)/60);return !h?'':(h===1?'o godzinę później':h===-1?'o godzinę wcześniej':'o '+Math.abs(h)+' godz. '+(h>0?'później':'wcześniej'))+' niż w Polsce';
}
function wtIn(k,d){""")
rep("""    if(CAM_BAN[k]){const s3=lab('Fotoradary:','korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.');s3.className='cb';C.append(s3)}   // Wersja 700""",
    """    if(CAM_BAN[k]){const s3=lab('Fotoradary:','korzystanie z ostrzeżeń o nich jest tu zakazane – aplikacja ich nie pokazuje.');s3.className='cb';C.append(s3)}   // Wersja 700
    if(ALC_C[k]){const s4=lab('Alkohol:',ALC_C[k]);s4.className='al';C.append(s4)}   // Wersja 702""")
rep("""    if(wtIn(k,d)){w=true;const s2=lab('Opony zimowe:',WT_C[k][2]);s2.className='wt';C.append(s2)}""",
    """    if(wtIn(k,d)){w=true;const s2=lab('Opony zimowe:',WT_C[k][2]);s2.className='wt';C.append(s2)}
    {const tz=tzTx(k,d);if(tz){const s5=lab('Czas:',tz+'.');s5.className='tz';C.append(s5)}}   // Wersja 702""")
rep('<span id="ver">wersja 701<','<span id="ver">wersja 702<')
open(dst,'w').write(s);print('zapisano',dst)
