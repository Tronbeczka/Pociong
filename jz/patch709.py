# Wersja 709: „Przepisy za granicą” w planerze – wiersz „Strefy w miastach:” przy krajach, w których wjazd do części miast wymaga czegoś przed wyjazdem:
# Niemcy (Umweltzone – zielona naklejka), Francja (ZFE – naklejka Crit’Air, tylko certificat-air.gouv.fr), Belgia (LEZ w Antwerpii, Gandawie i Brukseli –
# bezpłatna rejestracja auta z polską rejestracją), Holandia (strefy dla aut z silnikiem Diesla), Dania (Diesel – filtr albo Euro 5; auta sprzed 2011 r.
# – zgłoszenie na miljoezoner.dk), Włochy (ZTL – kamery, trasa może przez nie prowadzić); Polska – bez zmian (strefy czystego transportu, osobna informacja)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const CTRY_TZ={LT:'Europe/Vilnius',RO:'Europe/Bucharest',BG:'Europe/Sofia'};""","""const LEZ_C={   // Wersja 709: strefy w miastach – co zrobić przed wjazdem (ramka „Przepisy za granicą”); Polska – osobno (strefy czystego transportu)
  DE:'w wielu miastach (m.in. Berlin, Monachium, Stuttgart, Kolonia, Frankfurt nad Menem) strefy ekologiczne (Umweltzone) – wjazd tylko z zieloną naklejką (Umweltplakette), także autem z Polski.',
  FR:'w strefach ZFE (m.in. Paryż, Lyon, Grenoble, Strasburg) potrzebna naklejka Crit’Air, zamawiana wcześniej tylko na certificat-air.gouv.fr; starsze auta mogą mieć zakaz wjazdu.',
  BE:'w Antwerpii, Gandawie i Brukseli strefy LEZ – auto z polską rejestracją trzeba przed wjazdem bezpłatnie zarejestrować przez internet (Antwerpia i Gandawa – wspólnie, Bruksela – osobno), inaczej grozi mandat.',
  NL:'w Amsterdamie, Arnhem, Hadze i Utrechcie strefy ekologiczne dla aut z silnikiem Diesla – wjazd tylko od normy Euro 4 albo Euro 5 (zależnie od miasta).',
  DK:'w Kopenhadze, Frederiksbergu, Aarhus, Odense i Aalborgu strefy ekologiczne – auto z silnikiem Diesla musi mieć filtr cząstek stałych albo normę Euro 5, a zarejestrowane pierwszy raz przed 2011 r. trzeba wcześniej zgłosić (miljoezoner.dk).',
  IT:'w centrach wielu miast strefy ZTL (zona traffico limitato) – wjazd bez zezwolenia rejestrują kamery i grozi mandat; trasa może przez nie prowadzić, więc warto patrzeć na znaki.'};
const CTRY_TZ={LT:'Europe/Vilnius',RO:'Europe/Bucharest',BG:'Europe/Sofia'};""")
rep("""    {const tz=tzTx(k,d);if(tz){const s5=lab('Czas:',tz+'.');s5.className='tz';C.append(s5)}}   // Wersja 702""",
    """    {const tz=tzTx(k,d);if(tz){const s5=lab('Czas:',tz+'.');s5.className='tz';C.append(s5)}}   // Wersja 702
    if(LEZ_C[k]){const s6=lab('Strefy w miastach:',LEZ_C[k]);s6.className='lz';C.append(s6)}   // Wersja 709""")
rep('<span id="ver">wersja 708<','<span id="ver">wersja 709<')
open(dst,'w').write(s);print('zapisano',dst)
