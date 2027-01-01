Wersje 691–694: kraje, winiety i limity – sprawdzane poza przeglądarką (Node).
  node kraje.js /tmp/app/v691.html    – 42 miejsca, szybkość
  node winiety.js /tmp/app/v692.html  – vigOf na trasach w AT, SI, CH, DE, IT, PL, CZ+AT
  node limity.js /tmp/app/v694.html   – limMw, limDefCtry, buildSP
obrysy_build.py – z Natural Earth ne_10m_admin_0_countries.geojson (GitHub nvkelso/natural-earth-vector) do napisów w aplikacji (shapely, tolerancja 0,003°)
obrysy_check.py – kontrola obrysów w Pythonie (shapely) na tych samych punktach
Wersja 697: kraje na trasie w planerze (ctryVia)
  node kraje_trasa.js /tmp/app/v697.html   – 9 tras po prostej (Praga, Wiedeń, Budapeszt, Kudowa–Náchod, krajowa, Görlitz, Wilno przez Białoruś, Berlin, Lublana)
  node kraje_trasa2.js /tmp/app/v697.html  – krótki wjazd do Czech i powrót, Racibórz–Wiedeń, Wenecja (poza obrysami)
Wersja 698: przepisy za granicą – opony zimowe (WT_C, wtIn)
  node zima.js /tmp/app/v698.html  – okresy w każdym kraju (dzień przed, pierwszy, ostatni, dzień po, 23:59, rok przestępny) i kraje z ramki na 9 trasach
Wersja 699: przejazdy za granicą i przy granicy (xAbrK)
  node przejazdy_granica.js /tmp/app/v699.html  – 15 miejsc (za granicą, przy granicy po obu stronach, Polska, morze; Świnoujście – obrysy Uznamu niedokładne), szybkość
Wersja 702: alkohol i różnica czasu w ramce „Przepisy za granicą”
  node czas.js /tmp/app/v702.html  – Litwa o godzinę później przez cały rok (także w dni zmiany czasu), inne kraje bez dopisku
Wersja 703: nowe kraje (HR, IT, BA, RS, RO, BG) i pas morza przy brzegu
  obrysy_build2.py 0.045  – obrysy z /tmp/ne/ne10.geojson z pasem morza (bufor minus ląd innych krajów), zapis do /tmp/ctry3/ctry.json
  node kraje2.js /tmp/app/v703.html  – miasta i wybrzeża nowych krajów, trasy (Split, Wenecja, Sofia, Warna, Dubrownik przez Bośnię), limity, czas
Wersja 707 i 710: limity.js dołącza też spCond i lanesDir (wołane przez spEntry)
Wersja 708: nowe kraje (NL, BE, LU, DK, FR)
  W708=1 OUTJ=/tmp/ctry4/ctry.json python3 obrysy_build2.py 0.045  – 20 krajów (Francja i Holandia – tylko część europejska); obrysy 15 wcześniejszych bez zmian
  node kraje3.js /tmp/app/v708.html  – miasta i wybrzeża nowych krajów, miejsca tuż przy granicach (informacyjnie: Vaals i Kerkrade wychodzą w Niemczech,
    Menton – poza obrysem), trasy po prostej (Amsterdam, Bruksela–Paryż, Luksemburg, Aarhus, prom do Danii), limity, oznaczenia „BE-VLG:rural” itp., alkohol,
    zima, fotoradary (Francja), czas, przejazdy za granicą, szybkość
Wersja 715: nowe kraje (LV, EE, FI, SE, NO)
  W708=1 W715=1 OUTJ=/tmp/ctry5/ctry.json python3 obrysy_build2.py 0.045  – 25 krajów (Norwegia bez Svalbardu, Wyspy Alandzkie – osobno w Natural Earth,
    poza obsługiwanymi); korytarze mostów i tuneli: Wielki Bełt (Dania), Sund (Dania do granicy 5,3 km od brzegu Szwecji, dalej Szwecja); obrysy
    19 wcześniejszych krajów bez zmian (Dania – z korytarzami)
  node kraje4.js /tmp/app/v715.html  – miasta, wybrzeża i wyspy nowych krajów, miejsca przy granicach (informacyjnie: Narwa poza obrysem, Tornio wychodzi
    w Szwecji), przeprawy (Wielki Bełt, Sund), trasy wzdłuż dróg (Via Baltica, E6 Malmö–Oslo, E4/E10 Oulu–Narwik, Hamburg–Kopenhaga–Malmö), limity, oznaczenia „SE:rural” itp., alkohol, zima, czas, bez zakazu
    fotoradarów, szary znak poza obsługiwanymi krajami (Londyn, Wyspy Alandzkie, Kijów – bez; tuż za granicą pod Brześciem – 90), szybkość
  kraje3.js – od 715 Malmö, Helsingborg, Göteborg (SE) i Oslo (NO) w obrysach
Wersja 718: promy na trasie
  node prom.js /tmp/app/v718.html  – trasa Gdańsk → Gdynia → prom → Karlskrona → Kalmar (po prostych): z krokiem promowym „kraje: Polska → Szwecja”,
    „ · prom 10 h 30 min”; bez oznaczenia promu – lista niepełna (unk); Gdańsk → Królewiec lądem – nadal nieznany kraj
Wersja 720: Grecja i Macedonia Północna
  W708=1 W715=1 W720=1 OUTJ=/tmp/ctry6/ctry.json python3 obrysy_build2.py 0.045  – 27 krajów (Grecja z większymi wyspami); 25 wcześniejszych bez zmian
  node kraje5.js /tmp/app/v720.html  – miasta, wybrzeża i wyspy, poza obsługiwanymi (Albania, Kosowo, Turcja, Czarnogóra), przejścia graniczne
    (informacyjnie), trasy Wrocław → Skopje → Saloniki i Sofia → Saloniki, limity (Macedonia poza zabudową – bez znaku), Zielona Karta, zima, czas
  kraje2.js – od 720 Skopje (MK) i Saloniki (GR) w obrysach; kraje3.js, kraje4.js, kraje5.js – dołączają GC_C (bdTx), gdy jest w pliku
Wersja 723: Czarnogóra i Albania
  W708=1 W715=1 W720=1 W723=1 OUTJ=/tmp/ctry7/ctry.json python3 obrysy_build2.py 0.045  – 29 krajów; Kosowo nadal poza obsługiwanymi
  node kraje6.js /tmp/app/v723.html  – miasta i wybrzeża, Kosowo poza, przejścia (informacyjnie), trasy Dubrownik → Kotor, Podgorica → Tirana,
    Skopje → Tirana, limity (Albania w zabudowie 40, Czarnogóra – autostrada bez zgadywania), Zielona Karta (AL – tak, ME – nie), zima
  kraje2.js, kraje5.js – od 723 Podgorica (ME) i Tirana (AL) w obrysach
Wersja 726: Kosowo
  W708=1 W715=1 W720=1 W723=1 W726=1 OUTJ=/tmp/ctry8/ctry.json python3 obrysy_build2.py 0.045  – 30 krajów (29 wcześniejszych bez zmian)
  node kraje7.js /tmp/app/v726.html  – miasta w Kosowie i sąsiedzi, przejścia (informacyjnie), trasy Skopje → Prisztina, Kukës → Prizren → Prisztina,
    Prisztina → Nisz, Nisz → Skopje (bez Kosowa), limity, INS_C (ubezpieczenie graniczne), WARN_C, bdTx(k, f) – Kosowo → Serbia
  kraje2.js, kraje5.js, kraje6.js – od 726 Prisztina i Prizren w obrysach; kraje3–7.js dołączają INS_C, WARN_C i (od 728) TRL_C z funkcjami trl…
Wersja 728: jazda z przyczepą
  node przyczepa.js /tmp/app/v728.html  – limity zestawu (trlCap, trlCls: autostrada, ekspresowa, w Polsce dwujezdniowa z ≥ 2 pasami, inna),
    zestaw cięższy niż 3,5 t, krótkie opisy (trlTx), bdTx z przyczepą i bez, dane TRL_C, kraj (trlCC); przełączniki – global.__el zamiast $
Wersja 729: jazda z przyczepą – czas przejazdu
  node przyczepa.js /tmp/app/v729.html  – także trlDur (krok 120 km/h → 80 w Polsce, prom i kraj bez danych – bez zmian, drugi raz – bez podwójnej poprawki,
    krok bez czasu), trlDurAll (kolejność tras po poprawce, alts tylko przy pierwszej, przyczepa wyłączona – bez zmian)
Wersja 730: przyczepa – Szwajcaria, Francja, Dania, Holandia
  node przyczepa.js /tmp/app/v730.html  – limity zestawu (Francja do 3,5 t – jak samochód: TRL_C.FR.a = null), przypomnienia, czas (Francja cięższy 130 → 90)
Wersja 732: Grecja – w zabudowie 30 (od 1 I 2026)
  node kraje5.js /tmp/app/v732.html  – N732: limDefCtry GR w zabudowie (ulice osiedlowe i lokalne 30, główne – bez znaku), „GR:urban” 30, przypomnienie GR
Wersja 733: przyczepa – Bośnia i Hercegowina, Serbia, Czarnogóra, Macedonia Północna, Bułgaria, Rumunia
  node przyczepa.js /tmp/app/v733.html  – limity zestawu i przypomnienia (także Kosowo → Serbia), Kosowo i Grecja – nadal bez danych
