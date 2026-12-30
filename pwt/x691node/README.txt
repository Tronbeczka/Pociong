Wersje 691–694: kraje, winiety i limity – sprawdzane poza przeglądarką (Node).
  node kraje.js /tmp/app/v691.html    – 42 miejsca, szybkość
  node winiety.js /tmp/app/v692.html  – vigOf na trasach w AT, SI, CH, DE, IT, PL, CZ+AT
  node limity.js /tmp/app/v694.html   – limMw, limDefCtry, buildSP
obrysy_build.py – z Natural Earth ne_10m_admin_0_countries.geojson (GitHub nvkelso/natural-earth-vector) do napisów w aplikacji (shapely, tolerancja 0,003°)
obrysy_check.py – kontrola obrysów w Pythonie (shapely) na tych samych punktach
