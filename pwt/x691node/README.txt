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
