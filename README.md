# Testy aplikacji (gałąź pomocnicza)

Środowisko testowe odbudowane w wersji 192: przeglądarka (Playwright) z lokalnymi danymi –
kafelki OpenFreeMap okolic Wrocławia (gałąź `test-data`), zamiennik Overpass i OSRM liczony
na wyciągu OSM (gałąź `testdata`, `pwt/osmload.py` → `osm.pkl`), przejazdy z repozytorium.

- `pwt/h.py` – wspólne narzędzia (launch, goto, fix, cam, settle, plan, roadpos)
- `pwt/t_*.py` – testy funkcjonalne (`APP=plik.html python3 t_core.py`)
- `pwt/vis.py` + `pwt/vcmp.py` – zrzuty porównawcze dwóch wersji i obraz różnic
- `lint/lintcmp.sh stara.html nowa.html` – nowe błędy ESLint (no-undef itd.)

## Wersja 199 – nowy moduł jezdni z pasami (etap 1)

- `jz/jz.js` – moduł (wstawiany do aplikacji przez `jz/patch199.py` z wersji 198)
- `node jz/test.js [jz.js]` – testy modułu na danych syntetycznych (Curie, rozwidlenie, przedłużenie, skrzyżowanie, kreski, most)
- `pwt/t_jz.py` – 10 sprawdzeń w 16 miejscach Wrocławia: brzeg bez wcięć, łagodna zmiana szerokości, linie nie wchodzą na inne jezdnie,
  linie odnóg się nie krzyżują, rozwidlenia od brzegów, mosty w częściach, czas pierwszej i kolejnych klatek
- `pwt/t_v199.py` – stary moduł wyłączony, nowy rysuje; panel pasów w nawigacji bez zmian
- `pwt/t_zoomjz.py` – płynna zmiana skali: linie nie znikają, geometria liczona rzadko
- `pwt/jzbench.py`, `pwt/fkdbg2.py`, `pwt/dipdbg.py` – pomiar czasu i podgląd rozwidleń / przebiegu szerokości

## Wersja 200 – szerokość jezdni jak na mapie

- `jz/patch200.py` – podmiana modułu w wersji 199 (`jz/jz.js`: jezdnia = szerokość zwykłej drogi z mapy, pasy dzielą ją między siebie,
  jezdnie obok siebie dzielą wspólne miejsce według liczby pasów)
- `pwt/t_jz.py` – 11 sprawdzeń, nowe: „jezdnia nie szersza niż zwykła droga z mapy pod nią”
- `pwt/t_v200.py` – stary moduł wyłączony, nowy rysuje, panel pasów bez zmian
- `pwt/fkone2.py` – podgląd szerokości odnogi przy węźle rozwidlenia

## Wersja 201 – z bliska drogi bez zlewania się w plamę

- `jz/patch201.py` – mnożnik szerokości dróg zależny od zbliżenia (`rwF`): do 1,2 px/m 2,4, na postoju ok. 1,55, z bliska 1,05
- `pwt/look5.py` – zrzut całego ekranu w punkcie przy zadanej skali (px/m), np. `look5.py tag "51.1085,17.0478,250,4.5,50"`
- `pwt/t_v201.py` – jak t_v200 dla wersji 201

## Wersja 202 – płynne przesuwanie i zbliżanie

- `jz/patch202.py` – poziomy szerokości dróg (8, co ok. 12 %) zmieniane po zatrzymaniu zbliżania; budowanie od wersji 199:
  `patch200.py` (moduł `jz/jz.js`) → `patch201.py` → `patch202.py`
- `jz/jz.js` – linie pasów w tle (porcje ~6 ms), fragmentami po ok. 300 m, tylko w widoku; w trakcie gestu bez nowej geometrii
- `pwt/t_perfmove.py` – przesuwanie palcem i zbliżanie na procesorze spowolnionym CDP (`RATE=4`): liczba i czas malowań, przeliczenia, rozdzielczość
- `pwt/t_zoomjz.py` – gest dwoma palcami: bez przeliczeń w trakcie, po geście właściwa szerokość i gotowe linie
- `pwt/jzbench2.py` – czas sieci / geometrii / linii (min i mediana z 9 prób)

## Wersja 203 – bez cieni budynków, stała szerokość dróg w czasie jazdy

- `jz/patch203.py` – 2 poziomy szerokości dróg (1,6 do 3,4 px/m, 1,15 powyżej), `BLD_SH=false` (bez cieni budynków i budowli)
- `pwt/t_autozoom.py` – jazda 0–62–0 km/h: kamera zmienia zbliżenie, a szerokość dróg i jezdnie z pasami zostają bez zmian; bez cieni budynków
- `pwt/t_v203.py` – jak t_v202 dla wersji 203


## Wersja 204 – powrót do dróg z wersji 198

Na prośbę „Cofnij do wersji sprzed nakładek na drogi”: plik to wersja 198 (d6f0e67) z numerem wersji i wyłączonymi cieniami budynków (jak w 203).
Moduł jezdni z pasami (199–203) i poziomy szerokości dróg zostają w historii (`jz/`, testy t_jz, t_v199–t_v203, t_zoomjz, t_autozoom) do ewentualnego powrotu.

- `jz/patch204.py` – `python3 patch204.py wersja198.html wynik.html`
- `pwt/t_v204b.py` – `python3 t_v204b.py wersja198.html wersja204.html`: płótno mapy piksel w piksel jak w 198 (3 miejsca), brak modułu jezdni z pasami, szerokość dróg ×2,4, cienie budynków w 198 są, w 204 brak
- `pwt/t_v204.py` – sprawdzenia t_nolane dla wersji 204

## Wersja 205 – przycisk „do auta” po wyszukaniu miejsca, strzałki pasów u góry ekranu

- `jz/patch205.py` – `python3 patch205.py wersja204.html wynik.html`: powrót z podglądu wyszukanego miejsca do ostatniej pozycji z GPS (przycisk „do auta”,
  „Wróć do mojej pozycji”, „Prowadź tutaj” – trasa od auta), dane o pasach w tle wzdłuż trasy dla panelu strzałek (tylko w nawigacji), bez strzałek na jezdni
- `pwt/t_v205.py` – `APP=wersja.html python3 t_v205.py`: powrót do auta (telefon bez nowego odczytu – śledzenie GPS przeglądarki testowej wyłączone na czas sprawdzenia),
  „Prowadź tutaj” po 3 i 35 s oglądania, podgląd śledzonego kierowcy, panel przy skręcie w prawo (Traugutta) i w lewo (Podwale) – też gdy zapytanie o manewr się nie udaje,
  brak rysowania na jezdni (linie pasów, strzałki przed manewrem, auto i trasa na pasie)
- `pwt/t_v204.py`, `pwt/t_v204b.py` – zmienne VER (numer wersji), REF i REF_SH (porównanie z wersją 204 bez cieni): `VER="wersja 205" REF=204 REF_SH=0 python3 t_v204b.py v204.html v205.html`

## Wersja 206 – linie pasów na jezdni od nowa (tylko linie na drogach z mapy)

- `ll/ll.js` – moduł linii pasów (wklejany do aplikacji przez `jz/patch206.py wersja205.html wynik.html`)
- `ll/test.js` – `node ll/test.js`: 30 testów na sztucznych drogach (jednokierunkowa, dwukierunkowa 2+2 i 2+1, dwujezdniowa, skrzyżowania z ważniejszą/mniej ważną drogą, wlot z boku,
  przybywający pas, pas kończący się na skrzyżowaniu, rozwidlenie 4 → 2+2, oneway=-1, brak drogi na mapie, wiadukt, ważniejsza droga obok, ciągłość kresek i kierunku na stykach,
  narożnik 84°, łuk 60 m, wydajność)
- `pwt/t_v206.py` – `APP=v206.html REF=v205.html python3 t_v206.py`: dane i linie bez trasy, przełącznik, kontrola jakości w 3 miejscach, brak przeliczeń przy zbliżaniu/przesuwaniu,
  wyłączone linie = mapa jak w 205
- `pwt/llqa.py` – kontrola w 8 miejscach Wrocławia: przecięcia linii różnych dróg, punkty poza jezdnią, zdublowane linie
- `pwt/t_lldrive.py` – jazda 3,4 km przy spowolnionym procesorze: malowanie i praca w tle (porównanie wersji)
- `pwt/t_v205.py` – z `LINES=1 VER="wersja 206"` dla wersji z liniami (dane o pasach pobierane też bez trasy)
- `pwt/look6.py`, `llspot.py`, `lldbg.py`, `llsamp.py` – zrzuty i diagnostyka linii w wybranym miejscu

## Wersja 207 – strzałki kierunków na jezdni

- `jz/patch207.py` – `python3 patch207.py wersja206.html wynik.html` (podmienia moduł `ll/ll.js` w aplikacji)
- `ll/test.js` – 39 testów (doszły strzałki: położenie na środkach pasów i przed skrzyżowaniem, dwa groty dla „prosto;w prawo”, same „prosto” bez strzałek,
  niezgodna liczba pasów, dwukierunkowa – strzałki obu kierunków przy swoich skrzyżowaniach, za krótki dojazd, kształt w obrębie pasa)
- `pwt/t_v207.py` – `APP=v207.html python3 t_v207.py`: strzałki w 4 miejscach (w pasie drogi, nie na przejściach dla pieszych, bez nakładania), widoczność zależna od przybliżenia,
  wyłączanie razem z liniami pasów
- `pwt/t_v206.py` – z `VER="wersja 207"`; przy zbliżaniu/przesuwaniu dopuszcza tylko przeliczenie dróg ze strzałkami, przy których doszły przejścia dla pieszych
- `pwt/arzeb.py` – diagnostyka: strzałki a przejścia dla pieszych

## Wersja 208 – komunikaty o przejściach i znakach mieszczą się w okienku

- `jz/patch208.py` – `python3 patch208.py wersja207.html wynik.html` (styl okienka #sig: zawijanie tekstu, szerokość do kolumny przycisków)
- `pwt/t_v208.py` – `APP=v208.html python3 t_v208.py`: 6 rodzajów komunikatów na ekranach 320–414 px i poziomo, rozmiar interfejsu 0 i 2 – tekst w okienku, okienko na ekranie i nie pod przyciskami
- `pwt/sigmeas.py` – pomiar przepełnienia okienka (do porównania wersji)
- `pwt/t_v207.py` – numer wersji z `VER`

## Wersja 209 – znaki i światła na mapie nie nakładają się po oddaleniu

- `jz/patch209.py` – `python3 patch209.py wersja208.html wynik.html` (grupy świateł skrzyżowań, miejsce dla każdej ikony bez nakładania, odstęp i rodzaje znaków zależne od oddalenia, ikony z gotowych obrazków)
- `pwt/t_v209.py` – `APP=v209.html REF=v208.html VER="wersja 209" python3 t_v209.py`: nakładanie ikon przy 6 przybliżeniach (płasko, pochylona, z trasą i bez, płynne oddalanie, jazda po trasie), miganie, grupy świateł, ustawienie gęstości znaków; z `REF` – porównanie liczby ikon, nakładań i czasu rysowania z poprzednią wersją (`REF=` pomija)
- `pwt/tlmeas.py` – pierwszy pomiar nakładania się ikon świateł w v208 (do porównania)
- uwaga: `t_dip`, `t_align`, `t_split` i `t_lanes` (części o płytach i pasach na jezdni z wersji 199–203) nie przechodzą od wersji 204 (cofnięcie dróg do v198) – tak samo w v208

## Wersje 210–217 – osiem usprawnień (porządek ikonek, pomiar, pasy, aplikacja, mapa offline, skrzyżowania)

Każda wersja: `jz/patchNNN.py` (`python3 patchNNN.py poprzednia.html wynik.html`) i test `pwt/t_vNNN.py` (`APP=… VER="wersja NNN" python3 t_vNNN.py`).

- 210 – fotoradary, zdarzenia, parkingi i stacje w jednym układzie bez nakładania (z porównaniem rysowania przejazdów z v209: `REF=v209.html`)
- 211 – licznik klatek z czasem warstw i „Kopiuj pomiar szybkości” (tryb właściciela)
- 212 – wskazówka pasa w zapowiedzi manewru (16 układów pasów, jazda trasą z danymi o pasach)
- 213 – ostrzeżenie o kończącym się pasie; `pwt/le_util.py` – trasy wzdłuż dróg z wyciągu OSM (`/tmp/wro/osm.pkl`), `pwt/le_survey.py` – przegląd ostrzeżeń na 6 trasach przez Wrocław
- 214 – aplikacja na ekranie głównym: `pwa/` – `sw.js`, `manifest.webmanifest`, `ikony/` (w repozytorium aplikacji w katalogu głównym); test na lokalnym serwerze z prawdziwym service workerem (`PWA=pwa python3 t_v214.py`)
- 215 – pełna mapa trasy w telefonie (oba przyciski to samo), samoczynne pobieranie (Wi-Fi / zawsze / przycisk)
- 216 – trasa i auto na właściwym pasie (pasy z linii pasów, wersja 206)
- 217 – powiększenie skrzyżowania: większe, wcześniej na szybkich drogach, z liniami pasów, strzałkami i trasą na pasie
- `pwt/h.py`: przeglądarka testów blokuje service workery (`service_workers='block'`) – service worker aplikacji (od wersji 214) nie może przejmować zapytań testu
- `pwt/reg.sh` – regresja: `bash reg.sh APP "wersja N" wynik.txt [testy…]`

## Wersja 218 – przycisk aplikacji zawsze widoczny, pytanie o nową wersję

- `jz/patch218.py`, `pwt/t_v218.py` (`APP=v218.html PWA=pwa VER="wersja 218" python3 t_v218.py` – lokalny serwer; plik `wersja.json` zmieniany w teście)
- w repozytorium aplikacji: `wersja.json` z numerem opublikowanej wersji – **przy każdej nowej wersji trzeba go zmienić** (aplikacja pyta wtedy o odświeżenie)
- `pwt/t_v214.py` – sprawdzenie trybu aplikacji z ikony przyjmuje też zachowanie od wersji 218 (potwierdzenie zamiast ukrycia przycisku)

## Wersja 219 – zdjęcia lotnicze (Geoportal, ortofotomapa GUGiK)

- `jz/patch219.py`, `pwt/t_v219.py` (`APP=v219.html VER="wersja 219" python3 t_v219.py`)
- Geoportal jest w testach nieosiągalny: kafelki WMTS (`TILEMATRIXSET=EPSG:3857`) zastępuje generator – szare tło i purpurowa kropka w znanym punkcie; test sprawdza, że kropka leży dokładnie tam, gdzie aplikacja rzutuje ten punkt (2D i 3D z obrotem)
- regresja wersji 219: t_core, t_junc, t_hold, t_plates, t_v205–t_v210, t_v216–t_v218, t_gest – wszystko zaliczone

## Wersja 220 – podpowiedzi adresów z TomTom, gdy Photon nie odpowiada

- `jz/patch220.py`, `pwt/t_v220.py` (`APP=v220.html VER="wersja 220" python3 t_v220.py`) – Photon i TomTom zastąpione w teście; sprawdza awarię, zawieszenie (5 s), pomijanie Photona przez 5 min i adres przytrzymanego miejsca

## Wersja 221 – ostrzejsze zdjęcia lotnicze, bez modeli budynków na zdjęciach

- `jz/patch221.py`, `pwt/t_v221.py` (`APP=v221.html VER="wersja 221" python3 t_v221.py`; potrzebny pyproj – `pip install pyproj`)
- ortofotomapa wysokiej rozdzielczości (WMTS HighResolution, EPSG:2180, kafelki 512 px): siatkę (początek E=100 000, N=850 000 m, piksel = ScaleDenominator·0,28 mm) i odwzorowanie PL-1992 sprawdzono zapytaniami GetFeatureInfo o arkusze ortofotomapy ±2 m od ich granic (Wrocław, Lublin); w teście kafelki generuje skrypt (położenie kropek liczy PROJ)
- Playwright podaje odpowiedzi z pominięciem CORS – odmowę przeglądarki test odtwarza podmianą `img.src`
- `pwt/t_v219.py` – od wersji 221 zapytania o zdjęcia wysokiej rozdzielczości (EPSG:2180) pomijane przy liczeniu poziomów; poziom zwykłych zdjęć może być o 1 wyższy
- regresja wersji 221: t_core, t_junc, t_hold, t_plates, t_v205–t_v210, t_v216–t_v220, t_gest – wszystko zaliczone

## Wersja 222 – na zdjęciach trasa i auto na właściwym pasie, linia trasy mieści się w pasie

- `jz/patch222.py`, `pwt/t_v222.py` (`APP=v222.html VER="wersja 222" python3 t_v222.py`), `pwt/aer.py` – sztuczne „zdjęcie lotnicze”: drogi z wyciągu OSM w prawdziwej szerokości z liniami pasów (kafelki EPSG:3857)
- test liczy położenie środka pasa niezależnie (tagi OSM drogi pod trasą) i porównuje z linią trasy narysowaną przez aplikację: drogi z danymi o pasach – do 0,1 m; bez danych – zgodnie z modelem względem osi drogi z kafelków mapy (ta oś bywa do ok. 0,75 m od osi w OSM)
- `pwt/t_v221.py` – dodatkowo stan ostrzejszych zdjęć w ustawieniach (od wersji 222)
- regresja wersji 222: t_core, t_junc, t_hold, t_plates, t_v205–t_v210, t_v216–t_v221, t_gest – wszystko zaliczone

## Wersja 223 – ostre zdjęcia nie znikają po ruszeniu mapy

- `jz/patch223.py` (+ `jz/hrplan223.js` – nowa funkcja hrPlan), `pwt/t_v223.py` (`APP=v223.html VER="wersja 223" python3 t_v223.py`)
- test: po przesunięciu mapy, zmianie przybliżenia, w szybkiej jeździe i przy malowaniu w mniejszej skali punkt kontrolny ma zostać ostry (nowe kafelki odpowiadają z opóźnieniem 4 s); na wersji 222 te sprawdzenia nie przechodzą (5/10) – tak test odtwarza zgłoszony błąd
- rysowanych kafelków wysokiej rozdzielczości najwyżej 16: w Chromium powyżej ok. 16 obrazków 512 px malowanie mapy przestaje być odkładane (ok. 110–140 ms zamiast 2 ms)
- `pwt/t_v221.py`, `pwt/t_v222.py` – liczenie kafelków bieżącego poziomu / okna (od wersji 223 rysowane są też wczytane kafelki spoza okna); przegląd z góry czeka na koniec oddalania

## Wersja 224 – ostre zdjęcia jako podkład całej mapy

- `jz/patch224.py` (+ `jz/hrplan224.js` – nowa funkcja hrPlan), `pwt/t_v224.py` (`APP=v224.html VER="wersja 224" python3 t_v224.py`; pyproj)
- usługa HighResolution ma poziomy 0–16; ScaleDenominator poziomów 8–13 z GetCapabilities; GetFeatureInfo na poziomach 10, 12 i 13 (Wrocław, okolice Oleśnicy) zwraca kolor piksela zdjęcia – grube poziomy mają obraz (podglądy mozaiki), więc nadają się na podkład
- test: świat w pełni pokryty ostrymi zdjęciami – od uruchomienia ani jednego zapytania o zwykłe zdjęcia i brak ich koloru na ekranie (3D aż po horyzont, 2D, oddalenie, duże oddalenie); po przesunięciu mapy (nowe kafelki opóźnione 3 s) też nie; świat „pół na pół” – na wschód od linii zwykłe zdjęcia, bez białego paska na granicy; awarie (błędy 503, brak odpowiedzi) – po chwili zwykłe zdjęcia; każdy widoczny wczytany kafelek bazowy jest rysowany (bez dziur)
- `pwt/h.py` – tryb dzienny/nocny z parametru także po przeładowaniu strony (dotąd po 19:00 strona po przeładowaniu przechodziła w tryb nocny i sprawdzenia kolorów zawodziły)
- `pwt/t_v221.py` – puste miejsca generatora są puste na każdym poziomie (jak w prawdziwej usłudze), generator zna poziomy 8–13; sprawdzenia: zapytania warstwy bazowej, szybka jazda – najwyżej poziom 14, oddalenie (0,6 px/m) – poziom 13
- `pwt/t_v223.py` – szybka jazda: najwyżej poziom 14; rysowanych najwyżej 32 (16 bazowych + 16 okna); pamięć do 56 przed przycięciem do 48; zmiana przybliżenia dalej od progu histerezy
- `pwt/x224.py` – pomiar malowania: wersja 224 (22–26 obrazków 512 px, bez zwykłych zdjęć) 1–2 ms; wersja 223 w tych samych widokach 82–106 ms (16 ostrych + ok. 90 zwykłych) – granica odkładania malowania w Chromium zależy od wszystkich obrazków, nie tylko ostrych
- regresja wersji 224: t_v224, t_v221–t_v223, t_v219, t_v220, t_core, t_junc, t_hold, t_plates, t_v210, t_v216, t_v217, t_gest – wszystko zaliczone

## Wersja 225 – auto dopasowane do drogi, bliższe przybliżenie, auto z góry zamiast strzałki

- `jz/patch225.py` (+ `jz/cartop225.js` – auto z góry: wymiary i rysunki 25 modeli, dopasowanie ikony), `pwt/t_v225.py` (`APP=v225.html VER="wersja 225" python3 t_v225.py`)
- test: na zdjęciach ikona 3D w prawdziwym rozmiarze (auto 1,8 m, najmniej 12 px); „+” do 40 px/m i nie dalej, „−” od razu (także po wyłączeniu zdjęć); auto z góry w widoku z góry: 36 × 94 px przy 20 px/m (±1 px), środek w miejscu auta (±1 px), przodem w kierunku jazdy (±2°), przy 2,8 px/m najmniej 12 px; mapa obrócona o 100° – auto z góry zamiast strzałki, histereza 55°/35°; światła stopu; wszystkie modele i lakier; bez zdjęć – ikona i granica 5 px/m jak dotąd
- `pwt/t_v222.py` – rozmiar auta na zdjęciach: od wersji 225 prawdziwy
- `pwt/t_v223.py`, `pwt/t_v224.py` – przybliżenie ustawione wprost (5 i ok. 4,5 px/m; „2,4” daje teraz na zdjęciach 6,7 px/m); t_v223 – po zmianie przybliżenia sprawdzany punkt kontrolny (ostry, bez zwykłych zdjęć), nie lista rysowanych poziomów; t_v224 – zapytania liczone od przeładowania strony (pierwsze wczytanie, jeszcze bez podstawionego Geoportalu, nie zamawia zdjęć)
- `pwt/x225.py` (zrzuty na sztucznym zdjęciu dróg z trasą), `pwt/x225g.py` (galeria aut z góry)
- regresja wersji 225: t_v225, t_v224, t_v223, t_v222, t_v221, t_v219, t_v220, t_core, t_junc, t_hold, t_plates, t_v210, t_v216, t_v217 – zaliczone na wersji ostatecznej; t_gest zaliczony na kompilacji różniącej się tylko wywołaniem setZoom przy przełączaniu zdjęć

## Wersja 226 – auto na zdjęciach większe (najmniej 20 px)

- `jz/patch226.py`, `pwt/t_v226.py` (`APP=v226.html VER="wersja 226" python3 t_v226.py`) – najmniejsza szerokość auta na zdjęciach 20 px (w 3D ikona 26,3 px, z góry 20 px), powyżej prawdziwy rozmiar (sprawdzone przy 9, 16 i 30 px/m), bez zdjęć bez zmian
- `pwt/t_v225.py`, `pwt/t_v222.py` – najmniejszą szerokość odczytują z aplikacji (`CARMIN`; w wersji 225 – 12 px)
- `pwt/x226.py` – zrzuty porównawcze 12 / 16 / 20 / 24 px (3D i z góry)
- regresja wersji 226: t_v226, t_v225, t_v224, t_v223, t_v222, t_v221, t_v219, t_core, t_hold, t_junc – wszystko zaliczone

## Wersja 227 – pierwotny rozmiar auta (także na zdjęciach)

- `jz/patch227.py`, `pwt/t_v227.py` (`APP=v227.html VER="wersja 227" python3 t_v227.py`) – na zdjęciach ikona auta jak w wersji 224: bez trasy 96 × 77 px (przy 2,8 / 20 / 40 px/m), na trasie 80% szerokości rysowanej drogi (30–96 px); auto z góry tak długie, jak szeroka byłaby ikona; bez najmniejszej szerokości z wersji 226
- `pwt/x227.py` – porównanie z wersją 224: te same wymiary ikony (96 × 77 bez trasy, 49 × 39 z trasą przy 2,8 px/m)
- `pwt/t_v225.py`, `pwt/t_v222.py` – sprawdzenia rozmiaru auta na zdjęciach: od wersji 227 pierwotny rozmiar
- `pwt/t_v226.py` – nieaktualny od wersji 227 (najmniejsza szerokość 20 px wycofana); nie wchodzi już do regresji
- regresja wersji 227: t_v227, t_v225, t_v224, t_v223, t_v222, t_v221, t_v219, t_core, t_hold, t_junc, t_plates – wszystko zaliczone

## Wersja 228 – zdjęcia lotnicze domyślną mapą

- `jz/patch228.py`, `pwt/t_v228.py` (`APP=v228.html VER="wersja 228" python3 t_v228.py`) – pierwsze uruchomienie (pusta pamięć): zdjęcia włączone i widoczne; ktoś z wyłączonymi zdjęciami: po aktualizacji raz włączone (znacznik `ortoDef228`), a gdy znów wyłączy – zostają wyłączone po przeładowaniu; po wersji 228 wyłączone zostają wyłączone
- `pwt/h.py` – testy zaczynają z rysowaną mapą (`ortoOn=false`, `ortoDef228=true` w pamięci), chyba że same włączą zdjęcia; wartość `None` w `ls` – klucza nie ustawiamy (jak przy pierwszym uruchomieniu)
- `pwt/t_v219.py` – opis sprawdzenia: test zaczyna od rysowanej mapy (od wersji 228 domyślnie są zdjęcia)
- regresja wersji 228: t_v228, t_v227, t_v225, t_v224, t_v223, t_v222, t_v221, t_v219, t_v220, t_core, t_junc, t_hold, t_plates, t_v210, t_v216, t_v217, t_gest – wszystko zaliczone

## Wersja 229 – rysowana mapa nie przebija przez zdjęcia lotnicze

- `jz/patch229.py` (+ `jz/hrplan229.js` – plan ostrych zdjęć z warstwą zapasową), `pwt/t_v229.py` (`APP=v229.html VER="wersja 229" python3 t_v229.py`)
- test: warstwa zapasowa dwa poziomy grubsza od bazowej (najwyżej 6 kafelków), wczytana od razu; po wczytaniu bazowych zapasowej nie rysujemy; po przesunięciu poza wczytane bazowe (nowe kafelki 4 s): zdjęcie z warstwy zapasowej, bez rysowanej mapy; przesunięcia o 450–650 m i w 3D o 550 m – pikseli rysowanej mapy < 0,5%; skok o 30 km – gładkie tło w barwie zdjęć; błędy Geoportalu (503) – rysowana mapa; poza Polską – rysowana mapa
- warstwa zapasowa rysowana tylko pod niewczytanymi kafelkami bazowymi (przycięta) – w pustych miejscach wczytanych bazowych zwykłe zdjęcia, jak dotąd (pierwsza kompilacja rysowała tam zapasową z białymi plamami – wykrył to t_v221)
- `pwt/t_v221.py` – `waitHR` czeka, aż nic się nie wczytuje przez 3 odczyty (płótno jest „pełne” od pierwszej klatki); klasyfikacja pustych miejsc pomija skrawki węższe niż 32 px (wykrywanie z założenia ich nie widzi – dotyczy grubszych kafelków zapasowych)
- `pwt/t_v219.py` – po włączeniu zdjęć czeka też na wczytane kafelki (nie tylko na „pełne” płótno)
- regresja wersji 229: t_v229, t_v228, t_v227, t_v225, t_v224, t_v223, t_v222, t_v221, t_v219 – zaliczone na wersji ostatecznej; t_v220, t_core, t_hold, t_junc (bez zdjęć) – zaliczone na pierwszej kompilacji

## Wersja 230 – mniej połączeń z zewnątrz

- `jz/patch230.py` (+ `jz/ovp230.js` – zapytanie Overpass po kolei), `pwt/t_v230.py` (`APP=v230.html VER="wersja 230" python3 t_v230.py`)
- test: odpowiadający serwer – jedno połączenie (dotąd trzy), pozostałe „nie pytano”; 503 albo „runtime error” w odpowiedzi 200 – od razu następny; milczący – następny po czasie oczekiwania (w teście 1,5 s); wszystkie z błędem – odrzucenie od razu; wszystkie milczą – odrzucenie po czasie zapytania, trzeci niepytany; okno stanu danych w trakcie: „czeka na odpowiedź” / „zapasowy”; zwykłe zapytania aplikacji – po jednym serwerze; kafelki rzeźby terenu: na rysowanej mapie pobierane, pod zdjęciami nie, po wyłączeniu zdjęć znów; grubsze kafelki mapy (nazwy miejscowości przy oddaleniu) zamawiane także przy zdjęciach
- pierwsza kompilacja wstrzymywała przy zdjęciach także grubsze kafelki mapy – wycofane (z nich `drawPlaces` bierze nazwy miejscowości)
- regresja wersji 230: t_v230, t_v229, t_v228, t_v225, t_v224, t_v221, t_v219, t_v220, t_core, t_junc, t_hold, t_plates, t_v210, t_v216, t_v217 – wszystko zaliczone

## Wersja 231 – mapa do samej góry ekranu (pod paskiem stanu)

- `jz/patch231.py`, `pwt/t_v231.py` (`APP=v231.html VER="wersja 231" python3 t_v231.py`) – pasek stanu iPhone'a symulowany przez CDP (`Emulation.setSafeAreaInsetsOverride`, 59 px u góry, 34 px u dołu)
- test: `apple-mobile-web-app-status-bar-style` = black-translucent; w przeglądarce (bez odstępu) układ jak dotąd (pasek danych 6 px od góry, bez przyciemnienia); z paskiem stanu: mapa od samej góry, bez banera pasek danych i ikony pod paskiem (≥ 63 px, przesunięte dokładnie o 59 px), przyciemnienie 1,35 × wysokość paska (nie łapie dotyku); z trasą baner od góry ekranu, napis poniżej paska; przeniesiona ikona zatrzymuje się pod paskiem; tło strony: w 3D kolor nieba (188, 211, 236), w 2D kolor tła mapy
- regresja wersji 231: t_v231, t_v230, t_v229, t_v208, t_core, t_junc, t_hold, t_plates, t_v210, t_v219, t_gest

## Wersja 232 – przyciski i karty na zdjęciach lotniczych

- `jz/patch232.py`, `pwt/t_v232.py` (`APP=v232.html VER="wersja 232" python3 t_v232.py`), `pwt/x232.py` (zrzuty przed/po na sztucznym zdjęciu lotniczym: 2D, jazda, wszystkie karty naraz, noc)
- test: przy zdjęciach klasa `orto` od pierwszej klatki; przyciski i karty ciemne (jasność tła ≤ 0,06 nawet nad białym zdjęciem), kontrast tekstu ≥ 4,5 nad białym i czarnym zdjęciem; znak ograniczenia i baner bez zmian; stany: prędkość ponad limit, pasek danych z ostrzeżeniem, kolor czasu dojazdu; wyłączenie zdjęć – białe karty, ponowne włączenie – ciemne; poza Polską (rysowana mapa) – białe karty; bez zdjęć jak dotąd; noc ze zdjęciami – wygląd nocny bez zmian
- regresja wersji 232: t_v232, t_v231, t_v229, t_v228, t_v219, t_v208, t_core – wszystko zaliczone

## Wersja 233 – auta dopracowane graficznie

- `jz/patch233.py` (+ `jz/rear233.js` – widok z tyłu: genCar i carPolish, `jz/top233.js` – widok z góry: carTopSvg), `pwt/t_v233.py` (`APP=v233.html VER="wersja 233" python3 t_v233.py`), `pwt/x233sheet.py` (arkusz wszystkich modeli z tyłu i z góry)
- test: 25 modeli × 2 widoki – poprawny SVG bez NaN, każde odwołanie do gradientu ma gradient w tym samym rysunku, id niepowtarzalne w całym dokumencie; lakier (czerwony sedan) z tyłu i z góry; ikona 96 × 77 px jak dotąd; nadwozie cieniowane (u góry jaśniejsze o ≥ 10); tablica w prostokącie tablicy (±1 px; dotąd w modelach z genCar obok); hamowanie – obie lampy i trzecie światło stopu; z góry wymiary rysunku jak dotąd, światła stopu w każdym aucie, środek auta w miejscu auta (±1,5 px)
- regresja wersji 233: t_v233, t_v232, t_v225, t_v227, t_v222, t_plates, t_core, t_hold, t_junc, t_v210 – wszystko zaliczone

## Wersja 234 – napisy i ikonki na mapie dopasowane do zdjęć lotniczych

- `jz/patch234.py`, `pwt/t_v234.py` (`APP=v234.html VER="wersja 234" python3 t_v234.py`), `pwt/x234.py` (zrzuty: przejazd na ul. Czajkowskiego, pociągi, fotoradar, światła – zdjęcia 2D/3D, noc, rysowana mapa)
- test: styl napisów z jednej klatki (podpięte strokeText/fillText nakładki i mapy): na zdjęciach etykieta przejazdu, nazwa pociągu, podpis pomiaru i nazwy ulic – jasne litery z ciemną obwódką; na rysowanej mapie w dzień jak dotąd; nocą podpis pomiaru i nazwa pociągu też z ciemną obwódką; ikonka na zdjęciach z cieniem (piksel 2 px pod nią nieprzezroczysty, obrazek większy o 3 px), na rysowanej mapie bez; pociąg „InterCity”: na zdjęciach ciemny cień przy obrysie, na rysowanej mapie biała poświata
- regresja wersji 234: t_v234, t_v233, t_v232, t_v229, t_v209, t_v210, t_core, t_junc, t_hold – wszystko zaliczone

## Wersja 235 – światła auta nocą

- `jz/patch235.py`, `pwt/t_v235.py` (`APP=v235.html VER="wersja 235" python3 t_v235.py`), `pwt/x235.py` (zrzuty nocą: 2D z góry, 3D z tyłu, hamowanie – zdjęcia i rysowana mapa)
- test: same światła rysowane na pustej nakładce (carBeams) i odczyt pikseli w punktach na ziemi w układzie auta: noc 2D i 3D – przed autem ciepła biel, dalej słabsza, za końcem snopu i z boku pusto, za autem czerwona poświata; w dzień nic; bez pozycji GPS nic; lampy tylne nocą rgb(232, 34, 43) (trzy na ikonie z tyłu, dwie z góry), przy hamowaniu rgb(255, 48, 48) i mocniejsza poświata; w dzień kolory jak w wersji 233
- regresja wersji 235: t_v235, t_v234, t_v233, t_v227, t_v225, t_plates, t_core, t_hold, t_junc, t_v210 – wszystko zaliczone

## Wersja 236 – poprawki z przeglądu mapy

- `jz/patch236.py`, `pwt/t_v236.py` (`APP=v236.html VER="wersja 236" python3 t_v236.py`); przegląd: `pwt/x236soak.py` (długa jazda z przełączaniem trybów, na końcu dziennik błędów aplikacji errLog – czysto w 4 przebiegach), `pwt/x236gal.py` (6 miejsc × 7 trybów mapy)
- test: światła nocą (pusta nakładka, piksele w układzie auta) – w 3D poświata od tyłu auta, w 2D od tylnego zderzaka, miękka w poprzek (≥ 4 poziomy), snop z miękkimi brzegami; cień auta od słońca (podstawione sunPos: 5°, 12°, 25°, 45°) – przy niskim słońcu ≤ 0,15 i przesunięcie ≤ 22 px; limity: trzy pierwsze zapytania o maxspeed z błędem 503 – ponowna próba po ok. 15 s i 60 na ekranie; „Zapisz to miejsce” i „Wróć” na zdjęciach ciemne, „Jedź tutaj” niebieski; pomiar szybkości z pozycją „mapa: zdjęcia lotnicze”
- `pwt/t_v235.py` – w 3D punkty pomiaru świateł liczone od tyłu auta (zmiana zamierzona w wersji 236)
- regresja wersji 236: t_v236, t_v235, t_v234, t_v233, t_v232, t_core, t_hold, t_junc, t_v210, t_plates – zaliczone

## Wersja 237 – komunikaty, panele z ustawień, czytelność nocą, przecinek dziesiętny, dzień lokalny

- `jz/patch237.py`, `pwt/t_v237.py` (`APP=v237.html VER="wersja 237" python3 t_v237.py`); przegląd: `pwt/x236ui.py` (wszystkie kategorie ustawień, plan trasy, wyszukiwarka – dzień/noc), `pwt/x237ui2.py` (osiągnięcia, historia, statystyki, obserwowane, zgłoszenie, tablica przejazdu), `pwt/x237land.py` (ekran poziomy), `pwt/x237pan.py` (czy przycisk w ustawieniach otwiera widoczny panel), `pwt/x236perf.py` (raport szybkości z jazdy: zdjęcia 3D, rysowana 3D, zdjęcia 2D)
- test: komunikat przy otwartych ustawieniach, w kategorii i w osiągnięciach – pod nagłówkiem (nie nachodzi na tytuł i „Wróć”), od razu; podpowiedź bez przycisków znika przy otwarciu ustawień; po zamknięciu wraca pod górny pasek; „Historia przejazdów”, „Statystyki przejazdów kolejowych”, „Zgłoszone problemy” z ustawień – panel na wierzchu (elementFromPoint); pole przekaźnika na całą szerokość, nocą ciemne; kontrast napisu na przyciskach z tłem akcentu ≥ 4,5 (dzień i noc); historia „6,2 km”, bez „undefined”; osiągnięcia „12,3 / 20 km”, statystyki „3,5 km”; nazwy plików z godziną lokalną; zegar przeglądarki (clock.install): 0:30 czasu lokalnego, dzień zmiany czasu (25 h) i noc po przejściu na czas letni – dzień, wczoraj, przedwczoraj, poniedziałki tygodni
- regresja wersji 237: t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 238 – komunikaty o braku połączenia po polsku, czas przejazdu w godzinach

- `jz/patch238.py`, `pwt/t_v238.py` (`APP=v238.html VER="wersja 238" python3 t_v238.py`); przegląd: `pwt/x237txt.py` (skan tekstów widocznych w wielu stanach: „undefined”, „NaN”, „Failed to fetch”, kropka dziesiętna), `pwt/x237off.py` (to samo bez internetu), `pwt/x237ui3.py` (plan trasy z opcjami, HUD, alarm, karta czekania), `pwt/x238rep.py` (zgłoszenia, szybkie ustawienia), `pwt/x238long.py` (długa trasa)
- test: TomTom bez połączenia / 429 / 403 / 503 (trasa w routach strony) – w planie trasy „bez danych o ruchu (…)” z powodem po polsku, bez surowego tekstu; wyszukiwarka bez połączenia; pobieranie trasy offline z błędem sieci iPhone’a („Load failed”); własne komunikaty bez zmian; fmtMin (7 min, 1 h, 3 h 7 min); trasa testowa 80 km (SYNTH_ROUTE) – „Trasa: 1 h 51 min · 80,0 km”, karta trasy i dolny pasek; historia „1 h 57 min (plan 1 h 51 min)”
- regresja wersji 238: t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_core, t_hold, t_junc, t_v210, t_plates – zaliczone

## Wersja 239 – iPhone w poziomie: bezpieczne marginesy (wcięcie, rogi, pasek „home”)

- `jz/patch239.py`, `pwt/t_v239.py` (`APP=v239.html VER="wersja 239" python3 t_v239.py`; porównanie układu bez marginesów z `REF`, domyślnie v238); przegląd: `pwt/x238safe.py` (zrzuty z zaznaczonymi strefami), `pwt/x239cs.py` (obliczone wartości CSS w poziomie), `pwt/x239rep.py` (panel zgłoszeń w poziomie), `tools/cssq.py` (reguły CSS z kontekstem @media dla selektora)
- marginesy iPhone’a przez CDP `Emulation.setSafeAreaInsetsOverride`: poziomo 59/59/21 px, pionowo 59/34 px
- test: w 11 stanach (jazda, komunikat, ustawienia, wygląd, osiągnięcia, plan trasy, wyszukiwarka, zgłoszenie, tablica przejazdu, historia, HUD) przyciski i napisy (przycięte do przewijanych rodziców, bez dołu treści przewijanej) poza strefami – poziomo i pionowo; bez marginesów (844×390, 390×844, 1180×820) położenie elementów jak w v238 (±1 px, bez elementów zależnych od chwili); w poziomie odsunięcia 59 + 10 px, dolny pasek 21 + 8 px; panel zgłoszeń przewijany, „Anuluj” osiągalny
- regresja wersji 239: t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 240 – baner w czasie nawigacji: pełne zdanie o przejazdach

- `jz/patch240.py`, `pwt/t_v240.py` (`APP=v240.html VER="wersja 240" python3 t_v240.py`); przegląd: `pwt/x239hw.py` (A8 przy 120 km/h: rysowana/zdjęcia, dzień/noc, 2D/3D)
- test: jazda A8 do celu ok. 4,7 km (ostatni odcinek bez „Potem”) – pod „Cel podróży” „Brak przejazdów kolejowych w najbliższych 1,2 km” (dotąd sam dopisek „W najbliższych … wg danych, które mamy”); przejazd w oddali w czasie nawigacji – „Przejazd kolejowy za 1,5 km”; z kolejnym manewrem nadal „Potem: …”; bez trasy tytuł i dopisek jak dawniej
- przegląd przed wydaniem: długa jazda z przełączaniem trybów (`x236soak.py`, zdjęcia dzień i rysowana noc) – 0 błędów aplikacji, strony i ostrzeżeń konsoli
- regresja wersji 240: t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_core, t_hold, t_junc, t_v210, t_plates – zaliczone

## Wersja 241 – większe bazowe przybliżenie przy aucie, wybór w ustawieniach

- `jz/patch241.py`, `pwt/t_v241.py` (`APP=v241.html VER="wersja 241" python3 t_v241.py`); przegląd: `pwt/x241zoom.py` (małe / średnie / duże / bardzo duże przy 0, 40 i 70 km/h – zdjęcia i rysowana, bez ręcznego zbliżenia), `pwt/x241set.py` (ustawienie w „Wygląd i mapa”), `pwt/x241dbg.py` (scena t_v234 przy nowym przybliżeniu)
- uwaga do testów: `goto(…, zoom=Z)` ustawia ręczne zbliżenie ×Z – widok w zrzutach z przeglądów był dotąd ok. 2× bliższy niż domyślny w aplikacji; widok domyślny: `setZoom(1)` (jak po „do auta”)
- test: domyślnie ×1,45 (postój 4,06 px/m, 40 km/h 2,97); ustawienie w „Wygląd i mapa” (4 opcje, „średnie”); zmiana działa od razu i po ponownym uruchomieniu; „+” i „do auta” wraca do wybranego; zdjęcia bez granicy 5 px/m; nieprawidłowa zapisana wartość → domyślne; widok całej trasy niezależny od wyboru
- zmiany starszych testów: `t_core` – próg kolorów mapy ≥ 30 (przy bliższym widoku 40 zamiast ok. 60); `t_v234` – scena przy dawnym przybliżeniu (`zoomPref=1`), bo przejazd 200 m przed autem trafiał pod górny pasek i etykieta czasem nie była rysowana
- regresja wersji 241: t_v241, t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 242 – bez mgły w widoku 3D: dalsza mapa pod szczegółową

- `jz/patch242.py`, `pwt/t_v242.py` (`APP=v242.html VER="wersja 242" python3 t_v242.py`); przegląd: `pwt/x242fog.py` (A8 przy 78 km/h: zdjęcia/rysowana, 3D/3D+ – brzeg mapy, wysokość nieba, zrzuty), `pwt/x242city.py` i `x242cityp.py` (miasto, dzień/noc, 3D i 3D+), `pwt/x242turn.py` (klatki w zakrętach – czy u góry nie ma dziur), `pwt/x242cost.py` (czas malowania szczegółowej i dalszej mapy z wymuszonym rysowaniem), `pwt/x242land.py` (poziomo)
- pomiar przed zmianą (v241): niebo z mgłą do 282 px (3D, 58,6°) i 332 px (3D+, 64°) z 844 – górne 33–40% ekranu; jasnych pikseli w pasie pod górnym paskiem 46% (3D) i 73% (3D+); po zmianie 0,8%
- test: zdjęcia 3D przy 78 km/h – bez nieba; dalsza mapa widoczna, ×4; kafelki grubszy poziom + ostrzejszy za brzegiem; jasne piksele < 5%; najwyżej 8 przemalowań w ok. 13 s; linia trasy bez mieszania z tłem (fcol); 3D+ – niebo najwyżej pod paskiem; rysowana 3D/3D+/noc; zamawianie tła z-12 (w testach kafelków z-12 nie ma – gałąź sprawdzona na kopii danych); 2D bez dalszej mapy; pogoda „mgła” bez zasłony; podpis ustawienia; przełączenie 2D→3D; poziomo 3D+; przy nachyleniu 20° dalsza mapa niemalowana
- regresja wersji 242: t_v242, t_v241, t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 243 – cała mapa do górnej krawędzi ekranu w 3D (bez nieba przy oddaleniu i w 3D+)

- `jz/patch243.py`, `pwt/t_v243.py` (`APP=v243.html VER="wersja 243" python3 t_v243.py`); przegląd: `pwt/x243zoom.py` (skale 4 → 0,02 px/m: niebo, brzeg mapy, zrzuty; `APP TAG [orto 1/0] [nachylenie]`), `pwt/x243b.py` (różne ekrany, w tym każda klatka w trakcie oddalania i obrotu; `APP TAG W H orto nachylenie`), `pwt/x243of.py` / `x243of2.py` (diagnoza stanu kafelków zdjęć)
- zgłoszenie: zdjęcia, bez trasy, postój, 3D, mapa oddalona – górne ok. 22% ekranu zajmowało niebo. Pomiar na v242 (390×844, zdjęcia, 3D): przy 4–0,3 px/m bez nieba, od 0,2 px/m w dół niebo do 181–192 px (dalsza mapa była wyłączona poniżej 0,3 px/m)
- przyczyny i zmiany: dalsza mapa przy każdej skali (na rysowanej – własne tło `wideF`, z-12 … z-5 wg jej skali); jej wielkość z geometrii (`farFneed`: brzeg 12 px nad ekranem z zapasem na oddalenie o 18%) – 3D ×4, widok kierowcy ×4,75, 3D+ ×7–7,5 (dotąd stałe ×4, w 3D+ brzeg tuż przy krawędzi – przy oddalaniu na chwilę pas nieba); przemalowanie od razu, gdy brzeg dochodzi do krawędzi; przy oddalaniu malowanie z wyprzedzeniem; perspektywa `PERSP` = 900 px × max(1, dłuższy bok / 812) – przy stałych 900 px na ekranach 932–956 px horyzont płaszczyzny w 3D+ wypadał na ekranie; na zdjęciach szczegółowe płótno zawsze wysunięte przed auto
- test: 375×812 (jak u zgłaszającego) – perspektywa 900 px, zdjęcia 3D przy 4 … 0,03 px/m bez nieba, 3D+ ×7,25; każda klatka przy oddalaniu przyciskiem (5×), płynnym (2 s) i obrocie o 90° – bez nieba; `proj()` zgodny z obrazem przeglądarki (punkt w `#rot`, getBoundingClientRect) przy 900, 935 i 1060 px; 844 i 956 px – bez nieba w 3D+; tło dalszej mapy z-10 / z-6 (kafelki zastępcze); jazda 108 km/h z trasą (3D z widokiem kierowcy, zdjęcia 3D+) – każda klatka bez nieba; poziomo 844×390
- zmiana narzędzi: `h.launch(…, routes=[(wzorzec, obsługa)])` – własne odpowiedzi testu rejestrowane przed wczytaniem strony. Zdjęcia lotnicze (`geo`) rejestrowane dopiero po `launch` bywały za późno: pierwsze zapytania szły do zablokowanej sieci, po 8 błędach bez żadnego sukcesu aplikacja uznawała zdjęcia za niedostępne (`ortoWarned`) i `t_v242` raz zawodził (dalsza mapa rysowana zamiast zdjęć) – tak samo na v242; `t_v242`, `t_v243`, `x236soak` używają już `routes`
- przegląd przed wydaniem: `x236soak.py` (zdjęcia dzień, rysowana noc) – 0 błędów aplikacji, strony i ostrzeżeń konsoli
- regresja wersji 243: t_v243, t_v242 (po zmianie `routes`), t_v241, t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 244 – po obróceniu telefonu strona nie zostaje pomniejszona

- `jz/patch244.py`, `pwt/t_v244.py` (`APP=v244.html VER="wersja 244" python3 t_v244.py`); przegląd: `pwt/x244rot.py` (pionowo → poziomo → pionowo, emulacja telefonu przez CDP `Emulation.setDeviceMetricsOverride` z orientacją ekranu; `APP TAG [route|free] [noc 0/1]`)
- zgłoszenie (Android, Chrome): po obrocie do poziomu i z powrotem przyciski i mapa w lewej górnej ćwiartce ekranu, nakładka (budynki 3D, trasa, światła auta) na całym ekranie. Odtworzone na v243 (411×772, dpr 2,625): skala strony 0,475, `innerWidth/innerHeight` 866×1627, układ strony 411×772, `#mk` 866×1627, prędkość nad górną krawędzią
- przyczyna: płótno `#mk` miało rozmiar z `innerWidth/innerHeight`; tuż po obrocie było jeszcze „poziome” i wystawało poza stronę (`position:absolute` względem bloku początkowego – `overflow:hidden` na `body` go nie przycinał), więc Chrome pomniejszał stronę do całej jej szerokości; potem `innerWidth/innerHeight` (obszar widoczny po pomniejszeniu) znów dawały za duże płótno – stan się utrwalał
- zmiany: `vpW()/vpH()` (`document.documentElement.clientWidth/clientHeight`) zamiast wszystkich `innerWidth/innerHeight` (rozmiar nakładki, rzut mapy, perspektywa, układ przycisków); `body{position:relative;overflow:clip}`; viewport `minimum-scale=1`; w danych diagnostycznych rozmiar układu i powiększenie strony
- test: 3 obroty tam i z powrotem (z trasą, nocą, 3D) – skala 1, strona nie szersza od ekranu, mapa / nakładka / przyciski na całym ekranie, nakładka zgodna z mapą; element wystający poza ekran nie poszerza strony; strona powiększona ×2 (`Emulation.setPageScaleFactor`) – nakładka i rzut z układu strony; 375×812, 3D+ po obrocie – perspektywa 900 px, bez nieba
- przegląd przed wydaniem: `x236soak.py` (zdjęcia dzień, rysowana noc) – 0 błędów aplikacji, strony i ostrzeżeń konsoli
- regresja wersji 244: t_v244, t_v243, t_v242, t_v241, t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 245 – wygląd „Semafor”: ekran jazdy

- `jz/patch245.py` (wkleja `jz/design/v245.css` na końcu arkusza i zmienia zapis tytułu banera), plan całej przebudowy wyglądu: `jz/design/plan.md`
- `pwt/t_v245.py` (`APP=v245.html VER="wersja 245" python3 t_v245.py`); przegląd wyglądu: `pwt/xaudit.py APP TAG [noc] [zdjęcia] [W H]` (14 stanów ekranu: bez trasy 3D/2D, jazda, przejazd, pociąg, alarm, komunikat, tablica przejazdu, zgłoszenie, wyszukiwanie, ustawienia), `pwt/xaudit2.py` (panele), `pwt/xcs.py` (obliczone style elementów w czasie jazdy), `tools/mont.py` (zestawienie zrzutów)
- zmiany: baner grafitowy (bursztyn z ciemnym tekstem, czerwień – tylko ostrzeżenia), hierarchia wskazówki (odległość 34 px, ulica 25 px, czasownik obok odległości, pas „Potem” – tło rysowane cieniem bez rozmycia, tekst w polu treści banera), `bigSet()` – tytuł w częściach (`.vb`, `.sep`, `.st`; `#big` ma `display:contents`, tekst całości bez zmian), przyciski 50 px, w poziomie podgląd skrzyżowania dopasowany do miejsca nad znakiem ograniczenia
- zmienione testy (zmiana zamierzona): `t_v231` mierzy `#big .st` (`#big` nie ma własnego prostokąta), `t_v232` – baner na zdjęciach taki jak na rysowanej mapie (grafitowy), `t_v239` – tło banera od krawędzi, znak manewru i odległość odsunięte o margines (bez osobnego tła pod strzałką)
- regresja wersji 245: t_v245, t_v244, t_v243, t_v242, t_v241, t_v240, t_v239, t_v238, t_v237, t_v236, t_v235, t_v234, t_v233, t_v232, t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone; `x236soak.py vec 1` – 0 błędów

## Wersja 246 – wygląd „Semafor”: panele

- `jz/patch246.py` (wkleja `jz/design/v246.css`), `pwt/t_v246.py` (`APP=v246.html VER="wersja 246" python3 t_v246.py`); przegląd: `pwt/xaudit2.py` (panele z podstawioną odpowiedzią Photon), `pwt/xplan.py` (planowanie trasy), `pwt/xsetdump.py` (lista wierszy ustawień)
- zmiany: listy wyboru w ustawieniach z opisem w treści opcji („Motyw: klasyczny”) zamienione na wiersz `label.selRow` (opis + sama wartość; obserwator zdejmuje opis po odbudowaniu opcji, np. lista głosów), „Mapa … Wektorowa”, wyniki wyszukiwania z ikoną, przyciski okienka historii, wyzwania dnia (`.chIt`, pasek `--p`), w planowaniu trasy „Samochód na mapie” na końcu `#rt`
- zmieniony test: `t_v241` – opis przybliżenia w wierszu, w opcjach same wartości (Małe, Średnie, Duże, Bardzo duże)
- regresja wersji 246: t_v246, t_v245 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone; `x236soak.py orto 0` – 0 błędów

## Wersja 247 – wygląd „Semafor”: ostrzeżenia

- `jz/patch247.py` (wkleja `jz/design/v247.css`), `pwt/t_v247.py` (karta pociągu z podstawionym `gtfsApproach` i pociągiem z torem; alarm); przegląd: `pwt/xalert.py` (przejazd i pociąg jak w dawnym trybie demo: daleko, blisko, alarm, fotoradar), `pwt/xtcard.py` (karta pociągu wypełniona ręcznie), `pwt/xaudit3.py` (ekran powitalny, wprowadzenie, HUD, ustawienia)
- regresja wersji 247: t_v247, t_v246 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 248 – wygląd „Semafor”: tablety i szerokie ekrany

- `jz/patch248.py` (wkleja `jz/design/v248.css`), `pwt/t_v248.py` (tablet 1180×820 i 820×1180, telefon pionowo i poziomo bez zmian, kafelek nagłówka ustawień); przegląd: `pwt/xaudit4.py` (pasy ruchu, cała trasa, duży interfejs, dojazd do celu)
- regresja wersji 248: t_v248, t_v247 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 249 – pasek dolny bez trasy

- `jz/patch249.py`, `pwt/t_v249.py` (podpowiedź mieści się w jednej linii na 390×844, 375×667 i 844×390; dotknięcie bez trasy – planowanie, z trasą – `routeOverview` jak dotąd)
- regresja wersji 249: t_v249, t_v248 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersja 250 – numery dróg, kierunki z drogowskazów, bieżąca droga

- `jz/patch250.py`, `jz/design/v250.css`, `pwt/t_v250.py` (tablice A/S/krajowa – czerwona, wojewódzka – żółta, E – zielona; zjazd „A4, 5: Jędrzychowice…”; głos „…, kierunek Jędrzychowice”;
  tabliczka bieżącej drogi na trasie i bez niej; okienko znaku przy drodze pod górnym paskiem, podgląd skrzyżowania nie nachodzi – pionowo i poziomo)
- `pwt/osrm.py`: zamiennik serwera tras podaje `ref` i `destinations` kroków (jak OSRM), wjazd na łącznik autostrady / drogi ekspresowej to `on ramp` / `off ramp`,
  przy `alternatives=true` – trasa alternatywna (odcinki najlepszej ×1,6; najwyżej 40% dłuższa, wspólna część ≤ 70%)
- regresja wersji 250: t_v250, t_v249 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone

## Wersje 251–255 – inspiracje z innych nawigacji (Mapy Google, Waze, Apple Mapy, Yanosik, TomTom)

- 251 `jz/patch251.py`, `pwt/t_v251.py`: ikony manewrów – rondo (pierścień, droga od wjazdu do zjazdu przeciwnie do ruchu wskazówek zegara, numer zjazdu;
  kąt z TomTom `turnAngleInDecimalDegrees`, gdy zgadza się z kierunkiem manewru, inaczej z kierunku), rozwidlenie, zjazd / wjazd, włączanie się, ostry skręt;
  `pwt/xicons.py` – arkusz ikon do obejrzenia
- 252 `jz/patch252.py`, `pwt/t_v252.py`: trasy alternatywne z OSRM (`alternatives=true` tylko w planowaniu i bez przystanków), etykieta „Najkrótsza”;
  odpowiedź TomTom (atrapa) – numery dróg, drogowskaz i kąt zjazdu w krokach; `pwt/xplan252.py` – zrzut planera
- 253 `jz/patch253.py`, `jz/design/v253.css`, `pwt/t_v253.py`: odcinkowy pomiar prędkości (relacje enforcement=average_speed, punkty from/to): średnia,
  głos przy przekroczeniu i wynik na końcu; zapowiedź niższego ograniczenia (mały znak + odległość). Odczyty testu z własnym zegarem – przed nimi bez
  szacowania pozycji „w tunelu” (`dr=null`), bo liczy się ono w czasie rzeczywistym
- 254 `jz/patch254.py`, `pwt/t_v254.py`: „Na światłach skręć…” (sygnalizator do 35 m od punktu skrętu), „Za przejazdem skręć…” (przejazd 15–150 m przed skrętem,
  jeszcze przed autem), w głosie „…, na światłach, …” / „…, tuż za przejazdem kolejowym, …”; długi czasownik na banerze w dwóch wierszach (krój ≥ 15 px jak w t_v245)
- 255 `jz/patch255.py`, `pwt/t_v255.py`: ostry zakręt na trasie (okno ≤ 100 m, ≥ 55°, promień z najkrótszego okna; ostrzeżenie od 45 km/h i ≥ 12 km/h ponad √(2,6·R);
  bez łuków przy manewrach); trasa testowa – `SYNTH_ROUTE` z łukami o promieniu 45 i 400 m; `pwt/xvis255.py` – dzień / noc / zdjęcia
- regresja wersji 255: t_v255 … t_v250, t_v249 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone (po poprawce kąta ronda z TomTom ponownie:
  t_v255 … t_v249, t_v245, t_core, t_junc)

## Wersje 256–260 – kolejne ulepszenia wzorowane na innych nawigacjach

- 256 `jz/patch256.py`, `pwt/t_v256.py`: „Potem:” z małą ikoną następnego manewru i tablicami numerów dróg, „Zaraz potem:” (bursztynowe), gdy następny manewr jest
  do 150 m za obecnym; z przystankiem po drodze dolny pasek: „przystanek GG:MM · cel GG:MM”
- 257 `jz/patch257.py`, `pwt/t_v257.py`: MOP-y (highway=rest_area/services, tylko po prawej stronie drogi) i bramki (barrier=toll_booth) – pasek „co dalej”
  (przejazdy kolejowe zawsze się mieszczą), mapa, głos „Za kilometr punkt poboru opłat.” (raz); linia trasy w zapytaniu co 1 km; przypomnienie o odpoczynku wskazuje MOP
- 258 `jz/patch258.py`, `pwt/t_v258.py`: parking przy celu – 1,5 km–300 m przed celem propozycja najbliższego parkingu (bez: dom, praca, cel = parking, krótka trasa),
  „Prowadź do parkingu”, po dojechaniu „Do celu jest około … metrów pieszo”
- 259 `jz/patch259.py`, `pwt/t_v259.py`: ostry zakręt bez trasy (ślad drogi z mapy; od 60 km/h, nie przy ograniczeniu do 50 km/h, nie bez danych o drogach wokół,
  nie na rondzie – junction=roundabout/circular); wspólne szukanie łuku (curveFind): bez załamań w jednym punkcie (łuk ≥ 3 próbki), na trasie także wyjazd z dużego ronda
  (do 350 m od wjazdu), w mieście (ograniczenie do 50 km/h, a przed danymi o ograniczeniach – na wszelki wypadek) tylko łuki o promieniu poniżej 35 m.
  `pwt/x259soak.py` – przejazd 26 km bez trasy / z trasą (60 km/h) z listą ostrzeżeń, `pwt/x259look.py`, `pwt/x259lookr.py` – zrzuty miejsc ostrzeżeń
- 260 `jz/patch260.py`, `pwt/t_v260.py`: przełączniki (domyślnie włączone): „Ostrzegaj o ostrych zakrętach”, „MOP-y i bramki na trasie”, „Proponuj parking przy celu”
  (Jazda i bateria), „Nazwa drogi nad paskiem dolnym” (Wygląd i mapa)
- `pwt/ovp.py`: zamiennik Overpass – `around` z łamaną: tylko komórki siatki wzdłuż łamanej i najpierw filtry tagów (długie trasy: z minut do ułamków sekundy)
- `pwt/t_v255.py`: droga testowa bez ograniczenia z pobliskiej ulicy (updLimit wyłączone, dane o drogach „wczytane”)
- regresja wersji 260: t_v260 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone (t_v259 po poprawce: ponownie t_v260 … t_v255, t_v250, t_v245, t_core, t_junc)

## Wersje 261–265 – dalsze ulepszenia wzorowane na innych nawigacjach

- 261 `jz/patch261.py`, `pwt/t_v261.py`: przy dużej prędkości zapowiedź z wyprzedzeniem – od 70 km/h „Za kilometr …”, od 100 km/h „Za 2 kilometry …”
  (tylko skręty, zjazdy, rozwidlenia, ronda i włączanie się); główna zapowiedź na ok. 12 s jazdy przed manewrem (300–600 m)
- 262 `jz/patch262.py`, `pwt/t_v262.py`: „Po drodze” w wyszukiwarce (z trasą, przy pustym polu) – stacje paliw, ładowarki, MOP-y, parkingi przy celu;
  „Przystanek” – nowa trasa przez wybrane miejsce (cel bez zmian), przy parkingu „Prowadź”; dolny pasek „przystanek GG:MM · cel GG:MM” także dla przystanków
  dodanych w czasie jazdy i z tras TomTom (rzut przystanku na trasę)
- 263 `jz/patch263.py`, `pwt/t_v263.py`: TomTom – brakujące kody manewrów (STRAIGHT, wjazd na autostradę / drogę ekspresową, zmiana jezdni, prom, zawracanie,
  przystanki WAYPOINT_*); dotąd takie wskazówki pomijano
- 264 `jz/patch264.py`, `pwt/t_v264.py`: „Przed nami” – dotknięcie banera w czasie jazdy z trasą: manewry do celu (ikona, tablice dróg, odległość od auta,
  odświeżana co 2 s) i przejazdy kolejowe na trasie (dotknięcie – tablica przejazdu); „Powtórz wskazówkę”; ostrzeżenie na banerze zamyka listę,
  a przy ostrzeżeniu dotknięcie banera jej nie otwiera; `pwt/x264night.py` – zrzut nocą
- 265 `jz/patch265.py`, `pwt/t_v265.py`: dwa manewry do 150 m od siebie w jednej zapowiedzi („…, a zaraz potem skręcić w lewo”; przy wskazówce pasa –
  osobnym zdaniem na końcu), strona celu w zapowiedziach dojazdu („Cel będzie po prawej stronie.”, na miejscu „Cel jest po prawej stronie.”),
  głos przy osiągnięciu przystanku („Dojechaliśmy do przystanku. Prowadzę dalej do celu.”)
- regresja wersji 265: t_v265 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – zaliczone (41 testów; t_v264 i t_v265 ponownie po dopisaniu marginesów listy w poziomie)

## Wersje 266–269 – „Przed nami” pełniej, „W pobliżu”, polecenia głosowe

- 266 `jz/patch266.py`, `pwt/t_v266.py`: na liście „Przed nami” przy przejeździe godzina, o której tam będziemy („z zaporami · ok. 14:32”),
  i „możliwe czekanie – pociąg ok. 14:31” (rozkład i opóźnienia; okno od ok. minuty przed do półtorej minuty po naszym przyjeździe, szersze im dalej,
  xDepartures pamiętane 30 s); korki i zamknięcia drogi z danych o ruchu (odcinki do 200 m od siebie łączone, krótsze niż 150 m pomijane,
  w korku „teraz” i pozostała długość)
- 267 `jz/patch267.py`, `pwt/t_v267.py`: na liście także fotoradary (z ograniczeniem; skierowane w przeciwną stronę i leżące obok trasy pomijane,
  dwa do 60 m od siebie – jeden wiersz), odcinkowe pomiary prędkości (ograniczenie i długość odcinka z relacji) i punkty poboru opłat (bramki jednego
  placu – jeden wiersz); wyłączone w ustawieniach – niewidoczne; sito komórek ok. 1 km wzdłuż trasy przed rzutem na trasę
- 268 `jz/patch268.py`, `pwt/t_v268.py`: „W pobliżu” w wyszukiwarce bez trasy – stacje paliw i ładowarki do 6 km, parkingi do 1 km, najbliższe pierwsze;
  „Prowadź” – plan trasy jak z podglądu miejsca; wyniki pamiętane 10 min (do 700 m od miejsca zapytania)
- 269 `jz/patch269.py`, `pwt/t_v269.py`: polecenia głosowe „powtórz” i „co przed nami” / „co dalej” (lista na ekranie i trzy najbliższe pozycje słownie,
  bez „jedź prosto”); jednorazowa podpowiedź przy pierwszej trasie („Dotknij górnego paska…”, gdy auto stoi lub ledwo rusza);
  `pwt/h.py`: domyślnie `hintSL=1` – testy nie widzą tej podpowiedzi, t_v269 ją włącza
- `pwt/x266soak.py`: przegląd błędów JS na całej trasie (dzień / `night`) z otwieraniem listy, wyszukiwarki, przeglądu trasy, HUD, tablicy przejazdu,
  przełączaniem 3D i nocy – wersje 265 i 269: 0 błędów
- testy wcześniejszych wersji dopasowane do zmian: `pwt/t_v264.py` (po rodzaju przejazdu jest teraz godzina), `pwt/t_v262.py` (bez trasy zamiast pustego miejsca bywa „W pobliżu”)
- regresja wersji 269: t_v269 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – 45 testów; po dopasowaniu t_v262 i t_v264 wszystkie zaliczone

## Wersje 270–274 – Android (udostępnianie, skróty), jazda pod prąd, wyszukiwanie w czasie jazdy

- 270 `jz/patch270.py` + `jz/patch270m.py` (manifest), `pwt/t_v270.py`: „Udostępnij → Przejazd” – share_target w manifest.webmanifest
  (GET ./?title=&text=&url=). Współrzędne z linków Map Google (!3d!4d przed @), Waze (ll=, to=ll.), Map Apple (ll=), OpenStreetMap (mlat/mlon, #map=),
  geo: (z nazwą w nawiasie) i samych liczb (min. 3 miejsca po kropce – nie numery domów). Ze współrzędnymi – podgląd miejsca, z adresem – wyszukiwarka
  z tym adresem, z samym krótkim linkiem – komunikat; parametry znikają z adresu strony; bez pytania o wznowienie trasy
- 271 `jz/patch271.py` + `jz/patch271m.py` (manifest) + `jz/icons271.py` (ikony `ikony/sk-*.png` 192×192, „any” i „maskable”), `pwt/t_v271.py`:
  skróty ikony aplikacji (przytrzymanie ikony na ekranie głównym) – Do domu, Do pracy, Szukaj, Auto (./?go=dom|praca|szukaj|auto)
- 272 `jz/patch272.py`, `pwt/t_v272.py`: jazda trasą pod prąd (zawrócenie, druga jezdnia do 100 m od linii trasy) – po ok. 60 m wstecz trasy z kierunkiem
  ponad 135° od niej i powyżej 15 km/h nowa trasa (nie przy zawracaniu w samej trasie); lista „Przed nami” w poziomie – panel po lewej szerokości banera,
  powiększana jak baner przy większych napisach; `pwt/x270soak.py` – przegląd błędów JS: jazda bez trasy z przerwami GPS i aplikacją w tle,
  zjechanie z trasy, obracanie ekranu (0 błędów); `pwt/x272look.py` – zrzuty nowych elementów w pionie i poziomie, w dzień i w nocy
- 273 `jz/patch273.py`, `pwt/t_v273.py`: miejsce udostępnione w trakcie jazdy (strona przeładowana, trasa przerwana) – „Trasa do: … – dodać „…”
  jako przystanek po drodze?” [Dodaj przystanek] [Wznów trasę] [Nie]; zapis przerwanej trasy czytany przed podglądem miejsca (podgląd go czyści)
- 274 `jz/patch274.py`, `pwt/t_v274.py`: wybór miejsca z wyszukiwarki w czasie jazdy (wynik, ulubione, „Po drodze”) nie kończy trasy –
  [Dodaj przystanek] [Nowy cel] [Anuluj]; pytanie z przyciskami na ekranie – podpowiedzi i komunikaty z kolejki czekają (uiBusy)
- regresja wersji 274: t_v274 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest – 50 testów, wszystkie zaliczone; `pwt/x266soak.py` na wersji 274 – 0 błędów

## Wersje 275–277 – poprawki z testów prawdziwych sytuacji na drodze (przystanek, pasy, przyjazd)

- 275 `jz/patch275.py`, `pwt/t_v275.py`: pominięty przystanek – auto ponad 200 m za przystankiem na trasie i daleko od niego: „Pominięto przystanek.
  Prowadzę dalej do celu.” i [Wróć do przystanku] [OK]. Dotąd przystanek zostawał po cichu na liście i przy najbliższym przeliczeniu trasy aplikacja kazała
  do niego wracać. Przystanek z dala od drogi – osiągnięty w najbliższym punkcie trasy (±40 m); `pwt/x275via.py` – scenariusz
- 276 `jz/patch276.py`, `pwt/t_v276.py`: „kończy się prawy pas” bez fałszywych alarmów – pas, który doszedł najwyżej 1,2 km przed swoim końcem (pas rozbiegowy
  przy cudzym wjeździe, krótki pas za skrzyżowaniem), tylko gdy trasa sama w tym miejscu wjechała na drogę (wjazd/włączenie się/rozwidlenie do 1,5 km,
  skręt do 300 m, albo trasa biegła łącznikiem – `rampAt`, atrybut ramp z mapy wektorowej); skan pasów od 600 m za autem.
  `pwt/t_v213.py` dopasowany (dwa pasy rozbiegowe przy jeździe jezdnią główną – bez ostrzeżenia; filtr skoków GPS przy starcie) i dołączony do regresji.
  `pwt/ttstub.py` – zastępnik TomTom Routing z lokalnego grafu (legs, guidance.instructions z kodami TomTom, odcinki korków przez `TT_JAM`);
  `pwt/x276voice.py` – zapis głosu i banera na całej trasie (OSRM albo `tt`); `pwt/x266soak.py` – opcja `tt`
- 277 `jz/patch277.py`, `pwt/t_v277.py`: „Dojechaliśmy do celu” tylko przy trasie (do 100 m) – auto daleko obok końca trasy nie kończy prowadzenia;
  `pwt/x278sc.py` – postój na światłach z dryfem GPS, przerwa GPS, korek (bez uwag)
- `pwt/t_v269.py`: podpowiedź o znaku przejazdu (xhint) ustawiona jako widziana – inaczej czasem wchodziła w kolejkę przed sprawdzaną podpowiedzią
- regresja wersji 277: t_v277 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213 – 54 testy; po poprawce t_v269 (2× powtórzony) wszystkie zaliczone

## Wersje 278–293 – głos, brak internetu, „Co nowego”, dostępność, bateria, szukanie w ustawieniach, polszczyzna, „Gdzie jestem”

- 278 `jz/patch278.py`, `pwt/t_v278.py`: sama zmiana nazwy drogi na wprost (krok „new name” z OSRM) bez „Proszę jechać prosto” – w porę zapowiadany
  następny prawdziwy manewr; tuż po manewrze, gdy następny jest dalej niż 3 km – „Proszę jechać autostradą A4 / drogą krajową numer 5 / prosto
  przez 16 kilometrów” (numer drogi z minionego manewru, przy wjeździe łącznikiem – z drogowskazu)
- 279 `jz/patch279.py`, `pwt/t_v279.py`, `pwt/x279net.py` (scenariusz): zjechanie z trasy bez internetu – raz „Brak internetu. Nową trasę wyznaczę,
  gdy wróci połączenie.” zamiast „Szukam nowej trasy” co 20 s, na banerze „Brak internetu – nowa trasa po odzyskaniu połączenia”, po powrocie sieci
  nowa trasa od razu
- 280 `jz/patch280.py`, `pwt/t_v280.py`, `pwt/x280look.py`: „Co nowego w aplikacji” – raz po aktualizacji, gdy aplikacja spokojnie czeka (bez trasy,
  podglądu i okienek), i na żądanie w ustawieniach („O aplikacji”); nowa instalacja – bez listy. `pwt/h.py`: testy startują z `seenVer=9999`
- 281 `jz/patch281.py`, `pwt/t_v281.py`, `pwt/x281axe.py` (przegląd axe-core 4 na 16 ekranach, `night` – w nocy): lista „Przed nami” przewijana
  z klawiatury, przejazdy na niej jako przyciski, górny pasek przy trasie jako przycisk (Enter/Spacja), Escape zamyka listę i oddaje fokus paskowi;
  stopka planu trasy bez przezroczystości (kontrast 4,3 → 6:1)
- 282 `jz/patch282.py`, `pwt/t_v282.py`, `pwt/x282look.py`: bateria – jednorazowa informacja o automatycznym trybie oszczędnym (poniżej 20%),
  „Podłącz ładowarkę” głosem i na ekranie przy ≤10% w czasie jazdy (raz na rozładowanie); poprawka: ręczny tryb oszczędny nie działał po ponownym
  uruchomieniu bez Battery API (Safari, Firefox) – późniejsze `var ecoOn=false` zerowało wartość
- 283 `jz/patch283.py`, `pwt/t_v283.py`, `pwt/x283look.py`: szukanie w ustawieniach – bez polskich znaków i z końcówkami („bateria” → „Tryb oszczędny
  baterii”), wartości list („wyciszone” → „Komunikaty”), dział jako jeden wynik, przejście do ustawienia z podświetleniem, „Wróć” do wyników, Escape, Enter
  (fokus na ustawieniu tylko z klawiatury); „Co nowego w aplikacji” bez emoji
- 284 `jz/patch284.py`, `pwt/t_v284.py`: „Co nowego” dla 281–283; „ile do celu”: „około 1 minuty”
- 285 `jz/patch285.py`, `pwt/t_v285.py`: wjazd łącznikiem – baner i lista „Skręć lekko w prawo na wjazd”, głos „proszę wjechać lekko w prawo na autostradę A4”
  (numer drogi z drogowskazu w bierniku), bez numeru – „proszę skręcić … na wjazd”; dotąd „Wjedź na zjazd”
- 286 `jz/patch286.py`, `pwt/t_v286.py`: liczby w mowie – po „około”, „do”, „od” przed jednostką słownie w dopełniaczu („około czterystu pięćdziesięciu metrów”,
  „do stu czterdziestu kilometrów na godzinę”, „około jednej godziny i pięciu minut”), zjazd z ronda liczebnikiem („drugim zjazdem”); tylko dla syntezatora
- 287 `jz/patch287.py`, `pwt/t_v287.py`: odmiana po liczbie – nagrody („1 nagroda / 2 nagrody / 5 nagród”), podsumowanie tygodnia, trasa offline, historia,
  kursy, „Odblokowano 5 nowych nagród”, „stacja za 3 kilometry”, „najbliższy pociąg będzie za minutę / za 3 minuty / za chwilę”
- 288 `jz/patch288.py`, `pwt/t_v288.py`: parking przy celu – „3 miejsca”, „1 miejsce”, „40 miejsc”
- 289 `jz/patch289.py`, `pwt/t_v289.py`, `pwt/x289look.py`: „Gdzie jestem” (panel zgłoszeń: „Wypadek lub awaria – gdzie jestem, 112”; polecenie głosowe
  „gdzie jestem”) – adres (Photon / TomTom), droga i kierunek jazdy, współrzędne z dokładnością (`gpsOk.acc`), „Zadzwoń 112”, „Udostępnij lokalizację”,
  wskazówki (światła awaryjne, kamizelka, trójkąt); drobny dopisek na karcie przejazdu bez przezroczystości (kontrast)
- 290 `jz/patch290.py`, `pwt/t_v290.py`: „Przed nami” – przy celu i przystanku „przyjazd ok. GG:MM” (jak na pasku dolnym, na bieżąco);
  szukanie w ustawieniach znajduje „Osiągnięcia i nowe samochody”
- 291 `jz/patch291.py`, `pwt/t_v291.py`: „Co nowego” dla 285–290
- 292 `jz/patch292.py`, `pwt/t_v292.py`: zwroty do kierowcy bez rodzaju męskiego („Jedziemy już ponad dwie godziny”, „Jesteś u celu”, „Poza trasą – szukam…”,
  „…gdy tam dojedziemy”, próbka głosu „Tak będą brzmiały komunikaty.”)
- 293 `jz/patch293.py`, `pwt/t_v293.py`: w nocy białe napisy na akcencie – tło #2563eb (5,2:1) zamiast #6aa9ff / #3b82f6 („Dodaj” w „Po drodze”, „Prowadź”,
  przycisk główny karty, znacznik wybranej trasy)
- zmienione testy: `pwt/t_v239.py` (baner od wersji 281 ma rolę przycisku – to nadal pasek z tłem, sprawdzana jest jego treść; tło także jako gradient),
  `pwt/t_v250.py`, `t_v252.py`, `t_v263.py`, `t_v265.py` (nowe brzmienie wjazdu; t_v265 przy szukaniu pary manewrów pomija ciche zmiany nazwy drogi
  z wersji 278), `pwt/t_v280.py` i `t_v284.py` (oczekiwana lista nowości i zapamiętana wersja liczone z testowanej wersji), `pwt/x266soak.py`
  (także „Gdzie jestem” i szukanie w ustawieniach)
- regresja wersji 287: 64 testy – 63 zaliczone, t_v239 po poprawce testu zaliczony; regresja wersji 293: t_v293 … t_v231, t_core, t_hold, t_junc, t_v210,
  t_plates, t_gest, t_v213 – 70 testów, 767/767 sprawdzeń; `pwt/x266soak.py tt` na wersji 293 – 0 błędów; `pwt/x281axe.py` na wersji 292 – w dzień
  0 naruszeń, w nocy jedno (kontrast „Dodaj”) – poprawione w 293

## Wersje 294–300 – fotoradar z ograniczeniem, „pomoc” w poleceniach głosowych, panel historii, polszczyzna, „Gdzie jestem” przy przejeździe

- 294 `jz/patch294.py`, `pwt/t_v294.py`: fotoradar i odcinkowy pomiar – w zapowiedzi ograniczenie z tagu maxspeed punktu albo relacji odcinka
  („Za 300 metrów fotoradar. Ograniczenie do 50 kilometrów na godzinę.”), krótko „Fotoradar, limit 50”; bez danych – jak dotąd; napis „limit PL:urban” → „limit 50”
- 295 `jz/patch295.py`, `pwt/t_v295.py`, `pwt/x295look.py`: „pomoc” / „co mogę powiedzieć” – okienko z przykładami poleceń i krótka odpowiedź głosem;
  po niezrozumianym poleceniu „Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.”; przycisk „Polecenia głosowe – przykłady” w „Głos i dźwięk”
  (tylko gdy przeglądarka rozpoznaje mowę); „zaparkowałam” jak „zaparkowałem”
- 296 `jz/patch296.py`, `pwt/t_v296.py`, `pwt/x296look.py`: historia, statystyki, podsumowanie jazdy – arkusz od dołu jak karta przejazdu (dotąd okno 70 px
  od góry zasłaniało baner ze wskazówką); w poziomie panel po prawej
- 297 `jz/patch297.py`, `pwt/t_v297.py`: liczby dziesiętne z przecinkiem („3,2 min”), „2 postoje / 5 postojów” zamiast „postoje/ów”
- 298 `jz/patch298.py`, `pwt/t_v298.py`, `pwt/xintro.py`: wstęp – „żółta informacja z ostrzeżeniem” zamiast nieaktualnego „czerwonego paska”
- 299 `jz/patch299.py`, `pwt/t_v299.py`: „Gdzie jestem” przy przejeździe (do 150 m) – wiersz z odległością i rodzajem przejazdu, przycisk karty awarii przejazdu,
  wzmianka w udostępnianym tekście
- 300 `jz/patch300.py`, `pwt/t_v300.py`: „Co nowego” dla 294–299
- `pwt/xscreens.py` – zrzuty kilku ekranów do przeglądu (planer, tablica przejazdu, osiągnięcia, statystyki, historia)
- zmienione testy: `pwt/t_v284.py`, `t_v291.py` (lista nowości rośnie – wpisy sprawdzane w tablicy NEWS, okienko z oczekiwaną listą z tej tablicy),
  `pwt/t_v295.py` (liczba grup przykładów z tablicy VHELP), `pwt/t_v241.py` (przed „widokiem całej trasy” czeka na gotową trasę – przy zimnym starcie
  liczyła się czasem dłużej niż 2,5 s i test bywał niestabilny; aplikacja bez zmian), `pwt/x281axe.py` (także „Gdzie jestem”, polecenia głosowe, historia)
- regresja wersji 300: 77 testów (t_v300 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213) – zaliczone, t_v241 po poprawce testu
  3 razy z rzędu; `pwt/x266soak.py night` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń na 16 ekranach

## Wersje 301–306 – polecenia głosowe (stacja paliw, ograniczenie, przystanki), wyjaśnienie ostrzeżenia o danych

- 301 `jz/patch301.py`, `pwt/t_v301.py`: „stacja paliw po drodze”, „gdzie zatankować”, „ładowarka”, „MOP” – najbliższe miejsce na trasie przed autem
  (lista „Po drodze”), a bez trasy – w pobliżu („W pobliżu”); podpowiedź z „Dodaj przystanek” / „Prowadź” i „Więcej” oraz krótka odpowiedź głosem
  („Najbliższa stacja paliw na trasie: Orlen, za 2 kilometry.”); „ile paliwa zostało” nie uruchamia szukania; ikony ⛽/🔌/🛣 w podpowiedziach
- 302 `jz/patch302.py`, `pwt/t_v302.py`: „jakie ograniczenie?”, „ile mogę jechać?” – „Ograniczenie prędkości: 50 kilometrów na godzinę.”
  (z przepisów, bez znaku w danych – „…, ogólne dla tego typu drogi.”), bez danych – „Nie znam ograniczenia prędkości w tym miejscu.”
- 303 `jz/patch303.py`, `pwt/t_v303.py`: „dodaj przystanek Sobótka” (miejsce z wyszukiwarki dopisane we właściwej kolejności) i „pomiń przystanek”
  (nowa trasa do kolejnego przystanku albo celu, odpowiedź po wyznaczeniu trasy, „Wróć do przystanku”; bez serwera tras przystanek zostaje)
- 304 `jz/patch304.py`, `pwt/t_v304.py`: „Co nowego” dla 301–303
- 305 `jz/patch305.py`, `pwt/t_v305.py`: dotknięcie żółtego ostrzeżenia o danych – wyjaśnienie prostymi słowami (brak rozkładu, brak internetu,
  opóźnienia sprzed…, zegar telefonu, przejazdy, mapa, korki) i co zrobić, przypomnienie o znakach i rogatkach, pod spodem dotychczasowy
  „Stan danych na żywo” i „Spróbuj ponownie” (teraz także wczytanie rozkładu); ostrzeżenie jest przyciskiem dla czytnika ekranu i klawiatury;
  zwykła informacja (bez ostrzeżenia) – jak dotąd „Stan danych na żywo”
- 306 `jz/patch306.py`, `pwt/t_v306.py`: „Co nowego” dla 305
- zmienione testy: `pwt/t_v295.py` (liczba grup przykładów z tablicy VHELP – lista rośnie)
- `pwt/t_v276.py`: lista wykrytych miejsc sprawdzana w oknie ostrzeżenia (ok. 200 m przed miejscem) – wcześniej, gdy dane o pasach jeszcze się
  doczytują, pas rozbiegowy bywał chwilowo na liście (bez ostrzeżenia głosem i w okienku) i test czasem kończył się niepowodzeniem; aplikacja bez zmian
- regresja wersji 306: 83 testy (t_v306 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213) – zaliczone (t_v276 po poprawce testu);
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń na 16 ekranach

## Wersje 307–313 – komunikaty, polecenia głosowe, polszczyzna liczb

- 307 `jz/patch307.py`, `pwt/t_v307.py`: przy niedostępnym rozkładzie zwykły użytkownik widzi „Ponawiam próby – sprawdź połączenie z internetem.”
  (dotąd „plik zip możesz też wskazać w ustawieniach” – plik i ręczne ładowanie są tylko w ustawieniach właściciela), na tablicy przejazdu
  „wczytuje się sam, gdy telefon ma internet”; przy błędzie innym niż brak sieci – „Spróbuj ponownie” w wyjaśnieniu ostrzeżenia; właściciel – jak dotąd
- 308 `jz/patch308.py`, `pwt/t_v308.py`: „Brak sygnału GPS” (szacowanie pozycji w tunelu) nie zastępuje podpowiedzi z przyciskami
  („Pominięto przystanek – Wróć do przystanku”, „Jesteś na parkingu – Zapisz”) – pojawia się po jej zamknięciu; test w wersji 307 kończy się niepowodzeniem
- 309 `jz/patch309.py`, `pwt/t_v309.py`: komunikaty bez czasowników w rodzaju męskim (głos syntezatora bywa kobiecy): „Zapisano miejsce parkowania”,
  „Brak zapisanego miejsca parkowania”, „Adres domu nie jest zapisany…”, „Nie znaleziono takiego miejsca”, „Znaleziono szybszą trasę”, „Wyznaczono objazd”,
  „Nie znaleziono objazdu”, „Mapa uproszczona – … wyłączono budynki 3D …”
- 310 `jz/patch310.py`, `pwt/t_v310.py`: polecenia głosowe – „prowadź do auta” (dotąd szukało adresu „auta”), „gdzie jest moje auto / mój samochód”
  (w czasie jazdy tylko odległość – podgląd miejsca kończy trasę); „gdzie zaparkować” – parking przy celu, bez trasy w pobliżu (dotąd zaparkowane auto);
  „jedź do najbliższej stacji paliw / ładowarki / na parking” – od razu (z trasą przystanek, parking – prowadzenie na parking przy celu, bez trasy – trasa);
  „pokaż całą trasę”, „wróć do jazdy”; „o której dojadę”, „kiedy będę na miejscu”; „zawieź mnie do …”, „jedź na …”; tryb nocny / dzienny tylko na wyraźne
  polecenie (dotąd „znajdź nocleg” włączało noc, „dzień dobry” – dzień); odpowiedź bez nazwy miejsca: „Najbliższa stacja paliw jest 900 metrów stąd.”
- 311 `jz/patch311.py`, `pwt/t_v311.py`: odległości w komunikatach (nowa funkcja `kmSay`): „Za kilometr przejazd kolejowy” (dotąd „Za 1,0 kilometra”),
  „Do celu zostały 2 kilometry”, „Do celu został kilometr”, „Najbliższy przejazd kolejowy za 2 kilometry”, odpoczynek „za około 2 kilometrów”,
  „Na trasie zostały 2 przejazdy kolejowe”, stromy zjazd „przez 22 kilometry”, „rozkład jazdy sprzed 1 doby”
- 312 `jz/patch312.py`, `pwt/t_v312.py`: „jedź do domu” – „Nie udało się wyznaczyć trasy.”, gdy planer zwróci błąd (dotąd cisza); „jedź do …” – „Trasa do: …”
  tylko po wyznaczeniu trasy; błąd wyszukiwania – „Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.”; test w wersji 311 – 3 niepowodzenia
- 313 `jz/patch313.py`, `pwt/t_v313.py`: „Co nowego” – wpis o nowych poleceniach głosowych
- zmienione testy: `pwt/t_v295.py` (przyjmuje „Zapisano miejsce parkowania”), `pwt/t_v309.py` (komunikat o braku miejsca parkowania z podpowiedzią)
- `pwt/xalts.py` – zrzuty tras alternatywnych do obejrzenia
- regresja wersji 313: 90 testów (t_v313 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 926 z 927 sprawdzeń – jedno niepowodzenie
  w `t_v237` (położenie podpowiedzi 100 ms po zamknięciu ustawień, 3 px), w dwóch osobnych uruchomieniach 30/30; `pwt/x266soak.py tt` – 0 błędów;
  `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 314–320 – mikrofon, polecenia głosowe, odmiana liczebników

- 314 `jz/patch314.py`, `pwt/t_v314.py`: odmiana liczebników w listach – zgłoszone problemy „1 próbka · 2 zdarzenia” (dotąd „1 próbek · 2 zdarzeń”),
  kopia ustawień „3 wpisy”, „przejechane ulice na mapie (2 pola)”, w diagnostyce „1 raz”, „2 obszary”, „1 polski”, „1 wcześniejsza wypowiedź przepadła”
- 315 `jz/patch315.py`, `pwt/t_v315.py`: mikrofon – komunikaty po polsku zamiast kodów przeglądarki („Błąd mikrofonu: no-speech” → „Nie słychać polecenia…”,
  „network” → „Rozpoznawanie mowy wymaga internetu.”, „audio-capture”, „not-allowed”), przerwane słuchanie bez komunikatu; niezrozumiane polecenie –
  na ekranie „Nie rozumiem „…”” z tym, co usłyszała aplikacja; dłuższa odpowiedź zostaje na ekranie dłużej. Test podstawia własne rozpoznawanie mowy
  (`webkitSpeechRecognition`) i wywołuje jego zdarzenia
- 316 `jz/patch316.py`, `pwt/t_v316.py`: „Teraz 2 stopnie / 1 stopień / 22 stopnie” (dotąd zawsze „stopni”); „kiedy pociąg” bez rozkładu – „Rozkład jazdy jest
  niedostępny – …” (dotąd zawsze „jeszcze się wczytuje”); zaparkowane auto także na „gdzie jest zaparkowany samochód”, „zaparkowane auto”, „moje auto”
- 317 `jz/patch317.py`, `pwt/t_v317.py`: „zakończ trasę” głosem w czasie jazdy kończy tylko prowadzenie – GPS i ostrzeżenia o przejazdach działają dalej
  (dotąd jak ✕: GPS wyłączony, ekran startowy); samo „anuluj” / „koniec” / „nieważne” – „Dobrze.” (dotąd kończyło trasę); „zgłoś …” bez rozpoznanego
  rodzaju – panel zgłoszeń; „zgłoś problem na drodze” nie jest już zgłoszeniem błędu aplikacji
- 318 `jz/patch318.py`, `pwt/t_v318.py`: „wyłącz tryb nocny” – tryb dzienny (dotąd włączało noc), „wyłącz tryb dzienny” – nocny, „tryb ciemny / jasny”;
  „wyłącz głos / dźwięk / komunikaty”, „nie mów” – wyciszenie (dotąd „Nie rozumiem”, a „nie mów” włączało komunikaty)
- 319 `jz/patch319.py`, `pwt/t_v319.py`: „jak dojechać do …”, „chcę wrócić do domu”, „wyznacz trasę do …”, „pokaż drogę do …”, „wracamy do domu” –
  jak „jedź do …”; „pokaż całą trasę” także zaraz po wyznaczeniu trasy (dotąd „Nie ma wyznaczonej trasy”) i w podglądzie trasy
- 320 `jz/patch320.py`, `pwt/t_v320.py`: „Co nowego” – wersje 315, 317, 319; przykłady poleceń: „Jak dojechać do Sky Tower?”, „Anuluj”
- `pwt/x318look.py`, `pwt/x320small.py` – zrzuty do obejrzenia (odpowiedzi głosowe, małe ekrany)
- zmienione testy: `pwt/t_v309.py` (komunikat o braku miejsca parkowania – początek zdania; dochodzi podpowiedź z wersji 310)
- regresja wersji 320: 97 testów (t_v320 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 991 z 991 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 321–328 – błędy trasy, odliczanie „Jedź”, planer, tablica przejazdu

- 321 `jz/patch321.py`, `pwt/t_v321.py`: błędy wyznaczania trasy po polsku – kod serwera (OSRM) z odpowiedzi: NoSegment – „start albo cel jest za daleko
  od drogi – wybierz punkt bliżej ulicy”, NoRoute – „nie ma drogi dojazdu między tymi miejscami” (dotąd „serwer tras: HTTP 400”, „nie znaleziono trasy
  (NoRoute)”); HTTP 429 – jak brak połączenia („… spróbuj za chwilę”)
- 322 `jz/patch322.py`, `pwt/t_v322.py`: szukanie w ustawieniach – „mikrofon”, „rozpoznawanie mowy” → „Polecenia głosowe – przykłady”, „mowa” → ustawienia głosu
- 323 `jz/patch323.py`, `pwt/t_v323.py`: na ekranie i w szukaniu pisownia z rozpoznawania mowy („Szukam: Sky Tower”, „Nie rozumiem „Zrób mi kawę””);
  polecenia rozpoznawane jak dotąd bez względu na wielkość liter
- 324 `jz/patch324.py`, `pwt/t_v324.py`: mikrofon – start słuchania odrzucony przez przeglądarkę: „Nie udało się włączyć mikrofonu. Spróbuj jeszcze raz.”
  (dotąd „Słucham…” bez słuchania); wyjątek przy tworzeniu rozpoznawania mowy – komunikat zamiast błędu strony
- 325 `jz/patch325.py`, `pwt/t_v325.py`: trasa wyznaczona głosem („jedź do domu”, „jedź do …”, „jedź do najbliższej stacji” bez trasy) przy otwartym
  planerze rusza sama po 8 s – odliczanie na przycisku („Jedź · 8” … „Jedź · 1”), jak w Waze; dotknięcie planera zatrzymuje odliczanie;
  w czasie jazdy (planer schowany) – bez odliczania
- 326 `jz/patch326.py`, `pwt/t_v326.py`: „Co nowego” – wersje 321 i 325
- 327 `jz/patch327.py`, `pwt/t_v327.py`: planer – „Najszybsza” tylko przy jednej trasie (dotąd dwie, gdy druga była wolniejsza o mniej niż pół minuty),
  pozostałe z prawie tym samym czasem – „Podobny czas”; ostatnie cele bez powtórki domu i pracy; „Zapisz jako Dom” schowane, gdy cel już jest domem
- 328 `jz/patch328.py`, `pwt/t_v328.py`: tablica przejazdu bez rozkładu – po nieudanym pobraniu „Rozkład jazdy jest niedostępny – aplikacja ponawia próby,
  gdy telefon ma internet. Na przejeździe patrz na sygnalizację i rogatki.” (dotąd zawsze „nie jest jeszcze wczytany … Poczekaj chwilę.”),
  w trakcie pobierania – „jeszcze się wczytuje”
- zmienione testy: `pwt/t_v312.py`, `pwt/t_v315.py`, `pwt/t_v319.py` („Szukam: …” i „Nie rozumiem „…”” bez względu na wielkość liter – od wersji 323
  pisownia z rozpoznawania mowy), `pwt/t_v307.py` (tablica przejazdu: także nowy tekst z wersji 328)
- `pwt/x325look.py` – zrzut odliczania na „Jedź”
- `pwt/t_v320.py`, `pwt/t_v326.py`: lista „Co nowego” sprawdzana tylko do swojej wersji (późniejsze wpisy nie zmieniają wyniku) – w regresji wersji 328
  `t_v320` z listą zapisaną na sztywno dawał 2 niepowodzenia (nowe wpisy 321 i 325); po poprawce 5/5
- regresja wersji 328: 105 testów (t_v328 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1036 z 1038 sprawdzeń (2 – `t_v320`
  przed poprawką testu); `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 329–332 – „czy jest szybsza trasa?”, podpowiedzi w planerze, tablica przejazdu

- 329 `jz/patch329.py`, `pwt/t_v329.py`: polecenie „czy jest szybsza trasa?” (także „przelicz trasę”, „omiń korek”, „lepsza trasa”) – sprawdza trasy od
  bieżącej pozycji (z korkami, gdy działa TomTom); szybsza o co najmniej 2 minuty – zmiana trasy i „Znaleziono szybszą trasę. Zaoszczędzimy około N minut.”,
  inaczej „Obecna trasa jest najszybsza.”; błąd – „Nie udało się sprawdzić tras…”; przykład w „Polecenia głosowe”. Test podstawia odpowiedź serwera tras
  (trasa przesunięta o ok. 1 km, krótsza o 5 minut)
- 330 `jz/patch330.py`, `pwt/t_v330.py`: planer na wąskim ekranie – krótsze podpowiedzi w polach („Start: Twoja lokalizacja”, „Przystanek (opcjonalnie)”,
  „Cel: ulica lub adres”), gdy pełne się nie mieszczą (pomiar szerokości tekstu przy każdej zmianie rozmiaru pola); na 320 px dotąd „Start: Twoja
  lokalizacja (GP”; od 360 px – pełne jak dotąd
- 331 `jz/patch331.py`, `pwt/t_v331.py`: „Co nowego” – wersja 329
- 332 `jz/patch332.py`, `pwt/t_v332.py`: tablica przejazdu bez rozkładu – bez dopisku „najbliższe pociągi (wg rozkładu i opóźnień na żywo)” pod nazwą
- regresja wersji 332: 109 testów (t_v332 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1061 z 1061 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 333–335 – unikanie autostrad głosem, szpital i apteka, wezwanie pomocy

- 333 `jz/patch333.py`, `pwt/t_v333.py`: „unikaj autostrad”, „bez dróg płatnych”, „autostrady dozwolone”, „płatne dozwolone” – opcje „Unikaj” z planera
  głosem (zapamiętane jak dotąd); w czasie jazdy od razu nowa trasa od bieżącej pozycji („Unikam autostrad. Nowa trasa jest gotowa.”), bez trasy –
  „Dotyczy następnych tras.”; „jedź do Krakowa bez autostrad”, „jedź do domu bez dróg płatnych” – opcja ustawiona przed wyznaczeniem trasy
- 334 `jz/patch334.py`, `pwt/t_v334.py`: „najbliższy szpital” (do 30 km, z izbą przyjęć), „gdzie jest apteka” (do 5 km) – zapytanie do OpenStreetMap
  na żądanie, odpowiedź głosem i podpowiedź z „Prowadź” (z trasą także „Dodaj przystanek”), nowe ikony szpitala i apteki; „jedź do najbliższego szpitala”
  – od razu trasa (z odliczaniem na „Jedź”), apteka w czasie jazdy – przystanek; „wezwij pomoc”, „zadzwoń na 112 / pogotowie”, „pomocy” – karta
  „Gdzie jestem” z „Zadzwoń 112” (aplikacja sama nie dzwoni). Test podstawia odpowiedzi OpenStreetMap
- 335 `jz/patch335.py`, `pwt/t_v335.py`: „Co nowego” – wersje 333 i 334
- 336 `jz/patch336.py`, `pwt/t_v336.py`: „Polecenia głosowe” – przykłady w nazwanych grupach („Dokąd jechać”, „W czasie jazdy”, „W nagłej sytuacji”, „Dźwięk”…);
  długie okienka otwierają się od początku treści (dotąd fokus na „OK” przewijał listę na sam dół), przyciski okienka przyklejone do dołu
- `pwt/x334look.py`, `pwt/x336look.py`, `pwt/x336short.py` – zrzuty do obejrzenia (podpowiedzi szpital / apteka, lista poleceń, krótkie okienko)
- regresja wersji 336: 113 testów (t_v336 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1090 z 1090 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 337–338 – więcej pytań kierowcy głosem

- 337 `jz/patch337.py`, `pwt/t_v337.py`: polecenia głosowe (dotąd „Nie rozumiem”): „czy są korki?” / „korki” / „jaki jest ruch?” – najbliższy korek na trasie
  („Korek za kilometr, na odcinku około 800 metrów. Dalej na trasie jeszcze jeden korek. Opóźnienie około 6 minut.”; „Jedziemy w korku, jeszcze około …”;
  bez danych o ruchu – „Brak danych o ruchu na tej trasie.”); „czy są fotoradary?” – najbliższy fotoradar / odcinkowy pomiar na trasie z ograniczeniem
  i ich liczbą, bez trasy – przed autem do 2,5 km (w kierunku jazdy); „jak szybko jadę?” – prędkość z GPS i ograniczenie; „która godzina?”;
  „głośniej” – wszystkie głośności o krok, „ciszej” – wskazówki i komunikaty drogowe (ostrzeżenia o pociągach bez zmian), odpowiedź już nową głośnością;
  „co teraz?”, „gdzie skręcam?”, „następny manewr” – jak „powtórz”; „ile kilometrów / minut do celu” – jak „ile do celu”; „jaka to ulica?”, „na jakiej
  jestem drodze?” – jak „gdzie jestem”; samo „przejazd” – najbliższy przejazd; „najbliższa stacja” – stacja paliw (nie stacja kolejowa ani metra);
  „zabierz mnie do …” – jak „jedź do …”; przykłady w „Polecenia głosowe”
- 338 `jz/patch338.py`, `pwt/t_v338.py`: „Co nowego” – wersja 337
- regresja wersji 338: 115 testów (t_v338 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1112 z 1112 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 339–343 – podpowiedzi w komunikatach, ustawienia na wąskim ekranie, miejsca w pobliżu głosem

- 339 `jz/patch339.py`, `pwt/t_v339.py`: komunikaty z podpowiedzią, co zrobić – „Brak pozycji GPS” (+ „Włącz lokalizację w telefonie i poczekaj chwilę
  na sygnał.”), „Najpierw wyznacz trasę” (+ „Dotknij przycisku „Wyznacz trasę” na mapie i wybierz cel.”), „Nie zapisano jeszcze miejsca parkowania”
  (+ „Po zaparkowaniu dotknij „Zapamiętaj miejsce parkowania” albo powiedz „zapamiętaj parking”.”); „jak szybko jadę?” przy odczycie GPS starszym
  niż 20 s – „Nie mam aktualnej pozycji GPS.” (dotąd dawna prędkość)
- 340 `jz/patch340.py`, `pwt/t_v340.py`: ustawienia na wąskim ekranie (320 px) – strzałka „›” odsunięta od tekstu długich przycisków (dotąd
  „Zapamiętaj miejsce parkowania›”), tekst zawija się przed strzałką
- 341 `jz/patch341.py`, `pwt/t_v341.py`: „gdzie jest toaleta?” – najbliższy MOP na trasie, inaczej stacja paliw (na trasie albo w pobliżu),
  z podpowiedzią „Toalety są zwykle na stacjach paliw i w miejscach obsługi podróżnych.”
- 342 `jz/patch342.py`, `pwt/t_v342.py`: „gdzie jest najbliższa pizzeria?”, „najbliższy bankomat”, „restauracja”, „hotel”, „kawa” („kawiarnia”),
  „jedzenie” („restauracja”) – wyszukiwarka adresów wokół auta (do 50 km), najbliższy wynik głosem („Najbliżej: Pizzeria Roma, 400 metrów stąd.”)
  i podpowiedź z „Prowadź” (z trasą także „Dodaj przystanek”); wynik „ulica – nazwa” podany nazwą. Test podstawia odpowiedzi wyszukiwarki
- 343 `jz/patch343.py`, `pwt/t_v343.py`: „Co nowego” – wersje 341 i 342
- `pwt/x336set.py` (ustawienia – każdy dział), `pwt/x340more.py` („Więcej opcji” w planerze, osiągnięcia) – zrzuty do obejrzenia
- regresja wersji 343: 120 testów (t_v343 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1137 z 1137 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersja 344 – alarm „Nadjeżdża pociąg” zawsze widoczny

- 344 `jz/patch344.py`, `pwt/t_v344.py`: alarm przy telefonie w poziomie (wysokość do 500 px) mieści się cały – mniejsze sekundy, lampy i odstępy,
  krzyż przejazdu z boku (dotąd przy 640×360 przycisk „Widzę” był ucięty u dołu, a krzyż u góry); alarm nad otwartym okienkiem (np. „Co nowego”
  po aktualizacji – dotąd okienko go przykrywało); ekran ładowania znika od razu, gdy pojawi się alarm (dotąd mógł go zasłaniać do 7 s po
  uruchomieniu). Test w wersji 343 – 6 niepowodzeń
- `pwt/x344look.py`, `pwt/x344al.py`, `pwt/x345land.py` – zrzuty do obejrzenia (alarm i lista „Przed nami” na małym ekranie i w poziomie,
  baner, czekanie na przejeździe, tablica, „Gdzie jestem”, planer w poziomie)
- regresja wersji 344: 121 testów (t_v344 … t_v231, t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213), 1149 z 1149 sprawdzeń;
  `pwt/x266soak.py tt` – 0 błędów; `pwt/x281axe.py` w dzień i w nocy – 0 naruszeń

## Wersje 345–347 – lista „Przed nami”, HUD i „Zanim ruszysz” na małym ekranie i w poziomie

- 345 `jz/patch345.py`, `pwt/t_v345.py`: lista „Przed nami” – tytuł w jednym wierszu (dotąd przy 320 px „Przed / nami”), na telefonie w pionie
  (poniżej 420 px) przycisk „Powtórz” zamiast „Powtórz wskazówkę” (pełna nazwa dla czytnika ekranu), tekst przycisku bez łamania
- 346 `jz/patch346.py`, `pwt/t_v346.py`: tryb HUD z telefonem w poziomie (tak najczęściej leży na desce rozdzielczej) – odległość z ikoną i prędkość
  obok siebie, komunikat pod nimi, rozmiary od wysokości ekranu; dotąd przy 844×390 prędkość była ucięta, a komunikat („Pociąg za 40 s”) poza ekranem.
  Test w wersji 345 – 2 niepowodzenia
- 347 `jz/patch347.py`, `pwt/t_v347.py`: ekran „Zanim ruszysz” – gdy punkty się nie mieszczą (w poziomie, ale też w pionie przy 390×844),
  pod listą „Przewiń, aby przeczytać wszystkie punkty ↓” i zanikanie u dołu, aż do końca listy; w poziomie punkty w dwóch kolumnach. Dotąd przy
  640×360 widać było 2 z 6 punktów bez znaku, że jest ich więcej (m.in. „Trzymaj ekran włączony”, „Nie obsługuj telefonu w czasie jazdy”)
- `pwt/x345hud.py`, `pwt/x346intro.py` – zrzuty do obejrzenia (HUD w pionie i poziomie, „Zanim ruszysz” i „Polecenia głosowe” w poziomie)

## Wersje 348–351 – przycisk „Wstecz”, HUD z ograniczeniem i przyjazdem, telefon w poziomie

- 348 `jz/patch348.py`, `pwt/t_v348.py`: przycisk „Wstecz” na Androidzie (i gest cofania) zamyka otwarte okno od wierzchniego – okno pytania,
  HUD, osiągnięcia, ustawienia (z kategorii najpierw do listy), „Przed nami”, zgłoszenia, wyszukiwarka, historia, karta przejazdu
  i „Gdzie jestem”, szybkie ustawienia, planowanie trasy, podgląd. Dotąd „Wstecz” od razu zamykało aplikację (koniec ostrzeżeń). Bez otwartych
  okien pierwsze „Wstecz” tylko podpowiada („Naciśnij Wstecz jeszcze raz, aby zamknąć aplikację”), drugie w ciągu 3 s zamyka. Wpis w historii
  dopiero po pierwszym dotknięciu strony (Chrome pomija przy cofaniu wpisy dodane bez udziału użytkownika – w Chromium bez okna strona jest
  „aktywna” od startu, więc test sprawdza ten warunek z podmienionym `navigator.userActivation`)
- 349 `jz/patch349.py`, `pwt/t_v349.py`, `pwt/x349hud.py`: tryb HUD – ograniczenie prędkości (czerwony pierścień bez białego wypełnienia,
  na szybie nie daje jasnej plamy; przerywany, gdy ograniczenie wynika z przepisów), prędkość na czerwono po przekroczeniu, pod komunikatem
  czas do celu, odległość i godzina przyjazdu; w pionie i w poziomie (także „120” przy 320×568 i 640×360) wszystko na ekranie
- 350 `jz/patch350.py`, `pwt/t_v350.py`, `pwt/x348drive.py`, `pwt/x348land.py`: w poziomie przegląd trasy w wolnym polu na prawo od banera
  i paska dolnego, gdy pole pod nimi jest niskie (dotąd przy 844×390 cel był pod paskiem); w czasie jazdy z trasą przy braku miejsca w lewej
  kolumnie chowa się najpierw wyszukiwarka, a mikrofon zostaje; panel zgłoszeń z przyciskiem zamknięcia w rogu i krótszym tytułem
  „Zgłoś zdarzenie” (w jednym wierszu także przy 320 px); „Powtórz wskazówkę” bez podwójnego odstępu
- 351 `jz/patch351.py`, `pwt/t_v351.py`: „Co nowego” – wpisy dla 348–350

## Wersje 352–357 – głos: „zamknij”, „tryb HUD”, odpowiedzi na pytania w okienkach; pierwsze uruchomienie

- 352 `jz/patch352.py`, `pwt/t_v352.py`: wyszukiwarka – „W pobliżu” i „Po drodze”: liczba miejsc w kategorii jako znaczek obok nazwy (w wybranej
  kategorii w kolorze akcentu); treść przycisku dla czytnika bez zmian („Parkingi 2”)
- 353 `jz/patch353.py`, `pwt/t_v353.py`: „zamknij” / „zamknij listę” / „schowaj” / „wstecz” głosem zamyka otwarte okno (jak „Wstecz”);
  „tryb HUD”, „wyłącz HUD” (dotąd „zakończ HUD” kończyło trasę); „Wstecz” w czasie alarmu „Nadjeżdża pociąg” nic nie robi – podpowiedź
  o zamykaniu aplikacji była pod alarmem, więc drugie dotknięcie zamykało aplikację w najgorszym momencie
- 354 `jz/patch354.py`, `pwt/t_v354.py`: polecenia głosowe ze znakami przestankowymi z rozpoznawania mowy („Głośniej.”, „Gdzie jestem?”,
  „Jedź do domu.”) działają jak bez nich; na ekranie nadal to, co usłyszała aplikacja
- 355 `jz/patch355.py`, `pwt/t_v355.py`: pierwsze uruchomienie – gdy przeglądarka jeszcze nie pytała o lokalizację, GPS włącza się po „Rozumiem”
  (prośba o dostęp po przeczytaniu ekranu i w odpowiedzi na dotknięcie), nad przyciskiem wyjaśnienie; ekran ładowania nie zasłania „Zanim
  ruszysz”. Gdy dostęp już jest albo to kolejne uruchomienie – GPS od razu, jak dotąd (test podmienia `navigator.permissions.query`)
- 356 `jz/patch356.py`, `pwt/t_v356.py`: odpowiedź głosem na pytanie w okienku z przyciskami – napis z przycisku, „tak” (pierwszy przycisk)
  albo „nie” („Nie” / „Już nie ma”, a gdy go nie ma – okienko znika); „Czy nadal tu jest?” – „Dziękuję.”; po dotknięciu mikrofonu okienko
  z pytaniem czeka 12 s na odpowiedź
- 357 `jz/patch357.py`, `pwt/t_v357.py`: „Co nowego” – wpisy dla 353, 354 i 356
- `pwt/t_v351.py` poprawiony: lista „Co nowego” po aktualizacji z 347 – test nie zakłada już, że nowszych wpisów nie ma (w regresji wersji 357 to
  był jedyny błąd, 1303/1304); tak samo `pwt/t_v357.py`
- `pwt/x355look.py` – zrzuty: „Zanim ruszysz” z wyjaśnieniem o lokalizacji (pion i poziom), znaczki z liczbą miejsc w wyszukiwarce

## Wersje 358–361 – pamięć w długiej jeździe, „Wstecz” w ustawieniach, propozycja instalacji

- 358 `jz/patch358.py`, `pwt/t_v358.py`: ustawienia – „Wstecz” (strzałka i przycisk Androida) przy wpisanym wyszukiwaniu najpierw czyści
  wyszukiwanie, z działu otwartego z wyników wraca do wyników, dopiero potem zamyka ustawienia
- 359 `jz/patch359.py`, `pwt/t_v359.py`: propozycja „Dodaj aplikację do ekranu głównego” – raz, przy trzecim uruchomieniu w przeglądarce, gdy
  przeglądarka pozwala zainstalować (albo to iPhone), auto stoi, nie ma trasy i ekran jest wolny; „Dodaj” otwiera okno instalacji
  (na iPhonie – instrukcję), „Nie teraz”; najwyżej ok. 2 min prób, potem przy następnym uruchomieniu
- 360 `jz/patch360.py`, `pwt/t_v360.py`: pamięć w długiej jeździe. Pomiar `pwt/x358mem.py` (trzy przejazdy tej samej trasy 26 km, po każdym
  sprzątanie pamięci): przed poprawką sterta 63 → 113 → 158 MB, po poprawce ok. 29 MB po każdym przejeździe. Przyczyny znalezione w zrzutach
  sterty (`pwt/x358snap.py`, `pwt/snapan.py` – największe Mapy i ścieżki od korzenia; `pwt/x360diag.py`, `pwt/snapmark.py` – kto trzyma
  oznaczone stare dane mapy): wyniki linii pasów (`LL.res`) i znaki przejść dla pieszych (`sg.zD`) trzymały całe dane mapy, dla których je
  policzono – teraz numer danych (`duid`) i układ odniesienia; wyniki dróg usuniętych z pamięci pasów usuwane razem z nimi; siatka linii pasów
  starej mapy zwalniana po zmianie mapy. Test: po przejeździe w inne miejsce i sprzątaniu pamięci poprzednie dane mapy znikają (WeakRef)
- 361 `jz/patch361.py`, `pwt/t_v361.py`: „Co nowego” – wpis dla 360

## Wersje 362–364 – głos: sama nazwa miejsca i „znajdź …”

- 362 `jz/patch362.py`, `pwt/t_v362.py`: sama nazwa miejsca głosem („Kraków”, „Galeria Dominikańska”) – dotąd „Nie rozumiem”; teraz wyszukanie
  i pytanie „Jechać do: Kraków?” (okienko „Jedź” / „Nie”, można odpowiedzieć „tak”). Bez szukania, gdy wypowiedź zaczyna się od polecenia
  albo pytania („włącz…”, „zrób…”, „ile…”, „czy…”) albo ma więcej niż 5 słów; wynik musi pasować do wypowiedzi (każde słowo od 3 liter
  zaczyna jakieś słowo nazwy) – „dzień dobry” nie trafi w ulicę „Dobra”
- 363 `jz/patch363.py`, `pwt/t_v363.py`: „znajdź …” / „szukaj …” / „poszukaj …” – najbliższe takie miejsce, jak „gdzie jest najbliższa …”
  („znajdź nocleg” → hotel, „znajdź restaurację” → restauracja); „znajdź parking / aptekę / toaletę / stację benzynową” – jak dotąd (osobne
  polecenia); `pwt/t_v310.py` poprawiony: „znajdź nocleg” sprawdzane już tylko pod kątem trybu nocnego (dotąd oczekiwało „Nie rozumiem”)
- 364 `jz/patch364.py`, `pwt/t_v364.py`: „Co nowego” (362, 363) i przykłady „Kraków”, „Znajdź nocleg” w pomocy głosowej
- Testy „Co nowego” `pwt/t_v351.py`, `t_v357.py`, `t_v361.py`, `t_v364.py` – lista po aktualizacji to najnowsze wpisy (najwyżej 7), własne wpisy
  testu nie muszą się już w niej mieścić (w regresji 364 t_v351 zakładał, że tak); `pwt/t_v290.py` – godzina przyjazdu na liście i na pasku
  może się różnić o 1 min na przełomie minuty (regresja 364: 06:41 / 06:42; osobno 3 × bez błędu). Regresja 364: 1354/1356, oba to błędy testów

## Wersje 365–367 – widok 2D/3D głosem, podgląd manewru z listy „Przed nami”

- 365 `jz/patch365.py`, `pwt/t_v365.py`: „widok 2D” / „mapa płaska” / „widok z góry” / „wyłącz 3D” i „widok 3D” / „włącz 3D” / „trójwymiarowa”
  (jak przycisk 2D/3D); czasowniki jazdy („jedź z góry”) nie są brane za nazwę miejsca (wersja 362)
- 366 `jz/patch366.py`, `pwt/t_v366.py`: lista „Przed nami” – dotknięcie manewru (także fotoradaru, korka, bramek) pokazuje to miejsce na mapie:
  lot nad skrzyżowanie (widok z góry, ok. 220 m, punkt na środku wolnego pola), powrót sam po 16 s albo przyciskiem – z poprzednim nachyleniem;
  wiersze to przyciski (klawiatura, czytnik); przejazdy kolejowe – jak dotąd tablica z pociągami
- 367 `jz/patch367.py`, `pwt/t_v367.py`: „Co nowego” (365, 366) i przykład „Widok 2D” w pomocy głosowej
- `pwt/x366look.py` – zrzut: lista „Przed nami” i podgląd manewru; `pwt/t_v364.py`, `t_v367.py` – lista „Co nowego” bez założenia, że własne
  wpisy się w niej zmieszczą (jak `t_v351.py`). Regresja 367: 1381/1381 w 144 testach

## Wersje 368–370 – podpis podglądu manewru, planowanie w poziomie w dwóch kolumnach

- 368 `jz/patch368.py`, `pwt/t_v368.py`: podgląd manewru z listy „Przed nami” – podpis „Podgląd: Skręć w lewo” i „Świdnicka · za 930 m · mapa
  sama wróci do jazdy” (na pasku u góry jest nadal bieżąca wskazówka)
- 369 `jz/patch369.py`, `pwt/t_v369.py`, `pwt/x368plan.py`: planowanie trasy w poziomie – po wyznaczeniu trasy dwie kolumny (adresy i opcje |
  wynik, trasy do wyboru, przejazdy); dotąd przy 640×360 wynik był pod przyciskiem „Jedź”, po przewinięciu. Bez trasy i w pionie jak dotąd
  (`#rtL`, `#rtR` z `display:contents`; dwie kolumny przez `:has()`)
- 370 `jz/patch370.py`, `pwt/t_v370.py`: „Co nowego” – wpis dla 369
- Sprawdzone przy okazji: pamięć przy postoju z włączoną aplikacją (`pwt/x368idle.py`, 10 min): 36,4 → 37,2 → 37,5 MB, bez wycieku;
  nowe elementy w trybie nocnym (`pwt/x368night.py`) – bez uwag
- 371 `jz/patch371.py`, `pwt/t_v371.py`, `pwt/x371set.py`: ustawienia w poziomie – działy w dwóch kolumnach (przy 844×390 widać wszystkie 6,
  przy 640×360 cztery; dotąd 2–2,5), wyszukiwarka i „Osiągnięcia” tej samej szerokości co lista, ciaśniejsze odstępy; linie między działami
  rysuje każdy dział sam (cień 1 px) – ukryty dział (np. tylko dla właściciela) nie psuje układu
- Poprawka w 369 przed publikacją: szersza ramka planowania w poziomie wchodziła pod wcięcie ekranu iPhone’a (regresja 370: `t_v239`
  „poziomo, plan trasy”) – teraz szerokość pomniejszona o marginesy wcięcia. `pwt/t_v310.py`: odpowiedź na „tryb dzienny” sprawdzana jako
  pierwsza wypowiedź (na trasie w tej samej chwili padła wskazówka nawigacji – regresja 370)
- Regresja 371: 1410/1410 w 148 testach. Dostępność noc: pierwszy przebieg pokazał 6 uwag kontrastu w „Przed nami” (kolory w trakcie
  pojawiania się panelu – półprzezroczyste), drugi przebieg i przebieg dla 367 bez uwag

## Wersje 372–374 – „Wstecz” do widoku jazdy, zgłoszenia w poziomie; zrzuty ekranu w manifeście

- 372 `jz/patch372.py`, `pwt/t_v372.py`: „Wstecz” przy przesuniętej mapie, w widoku całej trasy i w podglądzie manewru – powrót do widoku jazdy
  (jak przycisk powrotu), zamiast podpowiedzi o zamykaniu aplikacji; w widoku jazdy – jak dotąd
- 373 `jz/patch373.py`, `pwt/t_v373.py`, `pwt/x373rep.py`: „Zgłoś zdarzenie” w poziomie od 800 px – kafelki w trzech kolumnach, cały panel
  (z 112 i „Anuluj”) bez przewijania; węziej i w pionie – dwie kolumny
- 374 `jz/patch374.py`, `pwt/t_v374.py`: „Co nowego” (372, 373)
- Osobno (gałąź główna, poza `index.html`): `manifest.webmanifest` – trzy zrzuty ekranu (`ikony/ekran-jazda.jpg`, `ekran-alarm.jpg`,
  `ekran-noc.jpg`, 780×1688, `form_factor: narrow`) – bogatsze okno instalacji w Chrome na Androidzie; zrzuty z `pwt/x371shots.py`
  (bez żółtej informacji o braku danych testowych, bez motywu świątecznego), wstawka do manifestu – `pwt/manifest_shots.py`
- Regresja 374: 1431/1431 w 151 testach, dostępność dzień i noc bez uwag

## Wersje 375–376 – przykładowe ostrzeżenie o pociągu

- 375 `jz/patch375.py`, `pwt/t_v375.py`, `pwt/x375demo.py`, `pwt/x375demo2.py`: „Pokaż przykładowe ostrzeżenie o pociągu” (Ustawienia → Głos
  i dźwięk; głosem „test ostrzeżenia”, „pokaż przykładowe ostrzeżenie”) – pełnoekranowy alarm jak przy prawdziwym pociągu (odliczanie, lampki),
  z napisem „Przykład – tak wygląda ostrzeżenie” (na niskim ekranie w rogu: „Przykład”), sygnał, wibracja i komunikat „To tylko przykład…”
  z głośnością ostrzeżeń o pociągach; znika sam po kilku sekundach albo po „Widzę”; prawdziwy alarm nigdy nie ma tego napisu; przy wyłączonym
  alarmie pełnoekranowym – informacja i sam komunikat
- 376 `jz/patch376.py`, `pwt/t_v376.py`: „Co nowego” (375) i przykład „Test ostrzeżenia” w pomocy głosowej
- Przegląd ekranów w pionie (`pwt/x375tour.py`) – bez uwag; pomiar szybkości ze spowolnionym procesorem (`pwt/x375perf.py`) w środowisku testowym
  bez karty graficznej nie jest miarodajny (rysowanie płótna programowo)
- Regresja 376: 1446/1446 w 153 testach, dostępność dzień i noc bez uwag

## Wersje 377–378 – „Przykład ostrzeżenia” na ekranie startowym, „Cofnij” w ulubionych

- 377 `jz/patch377.py`, `pwt/t_v377.py`, `pwt/x377look.py`: „Zanim ruszysz” – przycisk „Przykład ostrzeżenia” (alarm z wersji 375) przy
  „Rozumiem”: w poziomie obok siebie („Rozumiem” szerszy), na wąskim ekranie w pionie jeden pod drugim, „Rozumiem” na dole
- 378 `jz/patch378.py`, `pwt/t_v378.py`: ulubione w wyszukiwarce – po ✕ okienko „Usunięto z ulubionych” z „Cofnij” (miejsce wraca na to samo
  miejsce listy); ✕ dla czytnika „Usuń z ulubionych: <nazwa>”
- Regresja 378: 1462/1462 w 155 testach, dostępność dzień i noc bez uwag

## Wersje 379–383 – przystanki z ✕, klawisz „Szukaj”, przerwa i zasięg głosem

- `pwt/x379monkey.py` (nowy): test „małpy” – losowe dotknięcia widocznych przycisków, wpisywanie w pola, komendy głosowe, obroty ekranu,
  „Wstecz”, przesuwanie mapy i jazda; zbiera błędy JavaScript. Na wersji 378: 7 ziaren × 250–400 kroków, 0 błędów
- 379 `jz/patch379.py`, `pwt/t_v379.py`, `pwt/x379look.py`: przystanki w planerze – ✕ przy każdym („Usuń przystanek”): dalsze przesuwają
  się w górę, puste dodatkowe pole znika, „Dodaj przystanek” wraca; „Dodaj przystanek” przy pustym polu przenosi do niego kursor; gdy w planerze
  widać trasę, wybór lub usunięcie przystanku liczy ją od nowa
- 380 `jz/patch380.py`, `pwt/t_v380.py`: Enter (klawisz „Szukaj”, enterkeyhint) w planerze wybiera pierwszą podpowiedź, a przed jej
  nadejściem szuka od razu; w wyszukiwarce miejsc to samo; strzałki po podpowiedziach; wiersze list (podpowiedzi, wyniki, ulubione,
  „Po drodze”) z rolą przycisku, Tab i Enter/spacją
- 381 `jz/patch381.py`, `pwt/t_v381.py`: głos – „jestem zmęczony”, „zróbmy przerwę”, „przerwa na kawę” (ostrzeżenie przy zmęczeniu, MOP albo
  stacja po drodze, bez trasy – stacja w pobliżu); „dodaj przystanek na stacji”, „zatrzymaj się na MOP-ie” – od razu przystanek;
  „przystanek w Oławie” bez „dodaj”; „stacja po drodze”, „stacja ładowania po drodze”
- 382 `jz/patch382.py`, `pwt/t_v382.py`: głos – zasięg („ile paliwa zostało”, „jaki mam zasięg”, „czy starczy paliwa do celu”, „czy dojadę
  bez tankowania”, „ile mam baterii”): zasięg, stan baku/baterii, czy wystarczy do celu i gdzie zatankować po drodze
- 383 `jz/patch383.py`, `pwt/t_v383.py`: „Co nowego” (379–382) i przykłady w pomocy głosowej
- 384 `jz/patch384.py`, `pwt/t_v384.py`: „Wstecz” – gdy po komunikacie „Naciśnij Wstecz jeszcze raz…” otworzysz okno i zamkniesz je
  przyciskiem Wstecz, następne Wstecz znów tylko pokazuje komunikat (dotąd przez resztę 3 sekund zamykało aplikację; znalezione testem „małpy”)
- 385 `jz/patch385.py`, `pwt/t_v385.py`, `pwt/x385look.py`: wyszukiwarka – „Ostatnie cele” (do 5, bez ulubionych; ✕ z „Cofnij”, znika też
  z podpowiedzi planera), ulubione i ostatnie w wyglądzie wyników (ikona w kółku, linie, wielokropek), zaparkowane auto z ikoną „P”; przy
  wynikach wyszukiwania listy schowane; okno przewija się, gdy jest wyższe niż ekran
- 386 `jz/patch386.py`, `pwt/t_v386.py`: ulubione w poleceniach głosowych – „jedź do działki” → „Działka”, sama nazwa → „Jechać do: …?”;
  odmiana: słowa bez polskich znaków, końcówka do 3 liter różnicy, dopasowanie w obie strony („dom kultury” ≠ „Dom”)
- 387 `jz/patch387.py`, `pwt/t_v387.py`: podpowiedzi w planerze i wyszukiwarce – od razu dom, praca, ulubione i ostatnie cele (ikony domu,
  teczki, gwiazdki, zegara), potem wyniki z internetu bez powtórzeń; bez internetu własne miejsca zostają
- 388 `jz/patch388.py`, `pwt/t_v388.py`: głos – „pokaż ulubione”, „ostatnie cele”, „dodaj do ulubionych” / „zapisz to miejsce” (oglądane
  miejsce albo cel trasy), „jedź do ostatniego celu” / „poprzedni cel”
- 389 `jz/patch389.py`, `pwt/t_v389.py`: „Co nowego” (385–388) i przykłady w pomocy głosowej
- 390 `jz/patch390.py`, `pwt/t_v390.py`, `pwt/x390tab.py`: szerokie ekrany – „Osiągnięcia” szerokości listy ustawień; wyszukiwarka od 700 px
  jako panel z lewej (do 640 px); na tablecie „Zgłoś zdarzenie” i tablica odjazdów wyśrodkowane (do 680 px)
- Regresja 390: 1597/1599 w 167 testach; 2 niezaliczone: t_v383 (błąd testu – liczba wpisów „Co nowego” na sztywno, poprawiony) i t_v292
  (tekst „nadałeś” we wpisie 386 „Co nowego” – forma męska, zmieniony na „z Twoich ulubionych”; wersje 389–390 przebudowane); po poprawkach
  t_v292 6/6, t_v383 8/8, t_v389 8/8, t_v390 17/17. Dostępność dzień i noc bez uwag (też nowe listy, podpowiedzi, przystanki, Historia i dane –
  `pwt/x390axe.py`), długi test jazdy bez błędów

## Wersje 391–399 – dom i praca w ustawieniach, przystanki zgodne z trasą, „jedź do … przez …”, odporność danych

- 391 `jz/patch391.py`, `pwt/t_v391.py`: Ustawienia → Historia i dane – „Adres domu”, „Adres pracy” (adres po prawej, usunięcie
  z potwierdzeniem; bez adresu – podpowiedź) i „Wyczyść ostatnie cele” (liczba po prawej, ulubione zostają)
- 392 `jz/patch392.py`, `pwt/t_v392.py`: pola przystanków w planerze zgodne z trasą – przystanek osiągnięty/pominięty znika z pól (kolejna
  trasa nie zawraca do niego), dodany w czasie jazdy pojawia się w nich; przystanki z planera z nazwą w trasie
- 393 `jz/patch393.py`, `pwt/t_v393.py`: nowa trasa głosem („jedź do domu”, adres, ulubione, ostatni cel) – od auta, bez przystanków
  i startu wpisanych wcześniej w planerze
- 394 `jz/patch394.py`, `pwt/t_v394.py`: „Co nowego” (391–392)
- 395 `jz/patch395.py`, `pwt/t_v395.py`: „Jedź” przy wpisanym, niewybranym adresie – wyszukanie i pierwszy wynik (własne miejsca
  najpierw); nic nie znalezione – „nie znaleziono „…” – popraw cel”
- 396 `jz/patch396.py`, `pwt/t_v396.py`: uszkodzone dane w pamięci (ulubione, dom, praca, ostatnie cele) – błędne wpisy pomijane,
  współrzędne zamieniane na liczby
- 397 `jz/patch397.py`, `pwt/t_v397.py`: głos – „jedź do X przez Y” (cel i przystanek; dom, praca, ulubione, adresy; „przez Oławę”
  szukane też jako „Oława”)
- 398 `jz/patch398.py`, `pwt/t_v398.py`: „Co nowego” (395, 397), przykład „Jedź do Opola przez Brzeg”
- 399 `jz/patch399.py`, `pwt/t_v399.py`: po szybkim wyborze podpowiedzi (Enter, własne miejsce przed wynikami z internetu) lista nie wraca
  po chwili – czekające wyszukiwanie anulowane; w wyszukiwarce także przy zamknięciu okna
- `pwt/x394vhelp.py` (nowy): każdy przykład z pomocy głosowej w trzech stanach (bez trasy, jazda, podgląd miejsca) – odpowiedzi,
  „Nie rozumiem” i błędy strony
- 400 `jz/patch400.py`, `pwt/t_v400.py`: karty tras w planerze z godziną przyjazdu („… km · przyjazd 18:35”; przy wyjeździe o wybranej
  godzinie – od niej)
- 401 `jz/patch401.py`, `pwt/t_v401.py`: karty tras z główną drogą („przez DK94 · …”) – najdłuższy odcinek o tym samym numerze albo nazwie;
  numery krajowe i wojewódzkie jako DK/DW; tylko gdy obejmuje co najmniej ¼ trasy (albo 3 km)
- 402 `jz/patch402.py`, `pwt/t_v402.py`: dwa szybkie „Wstecz” (np. kategoria ustawień → lista → zamknięcie) nie zamykają aplikacji – wpis
  w historii wraca od razu po obsłudze „Wstecz”, nie po 60 ms (znalezione testem „małpy”)
- Regresja 402: 1669/1669 w 179 testach, dostępność dzień i noc bez uwag, długi test jazdy bez błędów; przykłady z pomocy głosowej
  (`pwt/x394vhelp.py`) w trzech stanach bez „Nie rozumiem” (poza nazwą miejsca, której zamiennik wyszukiwarki w teście nie zna); test
  „małpy” na 401: 2 ziarna × 400 kroków bez błędów (jedno wyjście z aplikacji – dwa szybkie „Wstecz”, poprawione w 402)

## Wersje 403–408 – pogoda i data głosem, „jedziemy”, karty tras, trasa od razu po wyborze celu

- 403 `jz/patch403.py`, `pwt/t_v403.py`: głos – pogoda także na „czy będzie padać”, „czy pada”, „jaka temperatura”, „ile stopni”, „czy będzie
  ślisko”; data na „jaki dziś dzień”, „którego dziś”, „jaka data”
- 404 `jz/patch404.py`, `pwt/t_v404.py`: głos – „start” / „jedź” / „jedziemy” / „rozpocznij nawigację” (rusza od razu z wyznaczoną trasą;
  bez trasy – „Dokąd jedziemy?”), „zatrzymaj / przerwij nawigację”, „następny skręt”, „inna trasa” / „trasa alternatywna”, „centruj” /
  „wróć do nawigacji”, „gdzie jest stacja”, „otwórz ustawienia”, „dziękuję”
- 405 `jz/patch405.py`, `pwt/t_v405.py`: „Co nowego” (400, 401, 403, 404), przykłady „Jedziemy”, „Czy będzie padać?”
- 406 `jz/patch406.py`, `pwt/t_v406.py`: karty tras – nazwa ulicy po dwukropku („przez: Legnicka” – bez odmiany), numer drogi bez zmian
  („przez DK94”); `pwt/t_v401.py` przyjmuje obie formy
- 407 `jz/patch407.py`, `pwt/t_v407.py`: wybór celu w planerze (podpowiedź, Enter, Dom / Praca / ostatni cel), gdy nie trwa jazda z trasą,
  od razu wyznacza trasę od GPS i pokazuje ją w planerze (czas, odległość, przyjazd, trasy do wyboru, przejazdy); „Jedź” rusza tą trasą,
  zamknięcie planera bez „Jedź” porzuca podgląd; w czasie jazdy nowy cel – dopiero po „Jedź”; przystanek i polecenia głosowe nie mylą stanu
- 408 `jz/patch408.py`, `pwt/t_v408.py`: „Co nowego” (407); `pwt/x407look.py` – zrzuty planera z trasą po wyborze celu (pion dzień/noc, poziom)
- Regresja 408: 1718/1718 w 185 testach, dostępność dzień i noc bez uwag, długi test jazdy bez błędów; test „małpy” na 408: 2 ziarna
  × 400 kroków bez błędów; `pwt/t_v404.py` poprawiony przed regresją (odliczanie przed ruszeniem widać tylko przy otwartym planerze,
  „następny skręt” po odczycie GPS)

## Wersje 409–415 – opcje trasy w planerze, kilka wyznaczeń trasy naraz, karty tras, planer bez starej trasy, nawyki

- 409 `jz/patch409.py`, `pwt/t_v409.py`: zmiana „Unikaj …” albo godziny wyjazdu przy trasie widocznej w planerze – trasa od razu od nowa
  (podgląd zostaje podglądem); bez trasy – sama zmiana opcji
- 410 `jz/patch410.py`, `pwt/t_v410.py`: kilka wyznaczeń trasy naraz – liczy się ostatnie; starsze, które skończą się później, oddają wynik
  ostatniego i nie nadpisują trasy, godziny wyjazdu ani komunikatów
- 411 `jz/patch411.py`, `pwt/t_v411.py`: karty tras – nazwa drogi wstawiana jako tekst (znaki „<”, „&” z danych mapy nie psują karty);
  godzina przyjazdu odświeżana co 30 s przy otwartym planerze i wyjeździe „teraz”
- 412 `jz/patch412.py`, `pwt/t_v412.py`: karty tras – „… km · przyjazd …” w jednym elemencie (równe odstępy)
- 413 `jz/patch413.py`, `pwt/t_v413.py`: „Co nowego” (409)
- 414 `jz/patch414.py`, `pwt/t_v414.py`: po usunięciu trasy planer bez starych kart tras, opisu, przejazdów, zgłoszeń, pogody i „Pobierz mapę
  trasy” (dotąd nieaktualna trasa, której karty nic nie robiły); zamiana startu i celu przy podglądzie z GPS porzuca podgląd
- 415 `jz/patch415.py`, `pwt/t_v415.py`: nawyki („Jedziesz do …?”) liczą tylko rzeczywiste wyjazdy – nie podgląd trasy bez „Jedź” ani
  każde przeliczenie tej samej trasy (ten sam cel raz na 30 min); podgląd zatwierdzony „jedziemy” też się liczy
- Regresja 415: 1749/1750 w 192 testach; niezaliczony 1: t_v411 – granica minuty (godzina przyjazdu odświeżona chwilę przed zmianą minuty),
  test przyjmuje teraz ±1 min, po poprawce 4/4. Dostępność dzień i noc bez uwag, długi test jazdy bez błędów, test „małpy” na 413 bez błędów

## Wersje 416–423 – „Zapisz w ulubionych”, „Pokaż trasę na mapie”, poprawki planera

- 416 `jz/patch416.py`, `pwt/t_v416.py`: planer – przy wybranym celu „Zapisz w ulubionych” (znika, gdy cel już jest w ulubionych); zapis
  domu, pracy i ulubionego potwierdza okienko, opis trasy zostaje; `pwt/t_v327.py` pomija nowy przycisk przy liczeniu „Zapisz jako …”
- 417 `jz/patch417.py`, `pwt/t_v417.py`: „Dom” / „Praca” bez adresu – podpowiedź w okienku zamiast w opisie trasy
- 418 `jz/patch418.py`, `pwt/t_v418.py`: „Co nowego” (416)
- 419 `jz/patch419.py`, `pwt/t_v419.py`: zapasowa wysokość „vh” obok „dvh” (wyszukiwarka, okienka) dla starszych przeglądarek
- 420 `jz/patch420.py`, `pwt/t_v420.py`: podgląd trasy w planerze (cel wybrany, bez „Jedź”) nie mówi wskazówek nawigacji; ostrzeżenia
  o pociągach, przejazdach i na drodze działają jak zawsze
- 421 `jz/patch421.py`, `pwt/t_v421.py`: zamknięcie planera zaraz po wyborze celu, zanim trasa się policzy, porzuca liczoną trasę (dotąd
  pojawiała się po chwili w stanie podglądu); usunięcie trasy („Zakończ”, zamknięcie podglądu) przerywa trwające wyznaczanie – spóźniony wynik
  nie przywraca trasy. Znalezione nowym testem „małpy” planera `pwt/x420plan.py` (losowe akcje w planerze, po każdym kroku sprawdzane
  niezmienniki: podgląd tylko przy otwartym planerze, bez trasy – bez kart tras, pola zgodne, brak błędów JS)
- `pwt/cmtcheck.py` (nowe narzędzie): czy komentarz „//” wstawiony w środek linii nie zakomentował dalszego kodu (dwa takie przypadki złapane
  przed testami w 417 i 420)
- 422 `jz/patch422.py`, `pwt/t_v422.py`: „Pokaż trasę na mapie” w planerze przy wyznaczonej trasie (przed „Jedź”) – cała trasa i trasy do
  wyboru na mapie (dotknięcie innej trasy ją wybiera), na dole „Wróć do planera” i „Jedź”; „Wstecz” wraca do planera, „jedziemy” rusza;
  `pwt/x420plan.py` – także te akcje i niezmiennik paska
- 423 `jz/patch423.py`, `pwt/t_v423.py`: trasa na mapie z planera – prędkościomierz i znak ograniczenia schowane; przyciski po lewej, na
  wysokości prędkościomierza (w poziomie dotykały mikrofonu), na wąskim ekranie „Wróć” (sięgały przycisku 3D); trasa nad nimi (pion) albo
  obok (poziom); dolny pasek od razu z czasem trasy (bez odczytu GPS zostawał „Dotknij, aby wyznaczyć trasę”), po usunięciu trasy – bez jej
  opisu; tabliczki drogi schowane, karta pociągu nad przyciskami; `pwt/x423look.py`, `pwt/x423rect.py` – zrzuty i kolizje przycisków
- `pwt/t_v310.py`: „pokaż całą trasę” – liczy się pierwsza odpowiedź (w czasie oczekiwania potrafił odezwać się komunikat o ograniczeniu
  prędkości – test raz nie przeszedł z tego powodu, powtórzony przechodzi)
- Regresja na 423: 1802/1803 (jedyny błąd – t_v310, opisany wyżej; po poprawce testu 28/28), dostępność (axe, dzień i noc) bez naruszeń,
  test długiej jazdy bez błędów

## Wersje 424–438 – obrót przy widoku trasy, polecenia głosowe planera, własne nazwy ulubionych, lista przejazdów w planerze, starsze iPhone'y

- 424 `jz/patch424.py`, `pwt/t_v424.py`: obrót telefonu przy widoku całej trasy (trasa na mapie z planera, podgląd z wybranego startu,
  przegląd trasy w jeździe) – widok dopasowany od nowa (dotąd po obrocie część trasy wypadała poza ekran), po ręcznym przybliżeniu bez zmian;
  na mapie z planera dotknięcie dolnego paska pokazuje całą trasę z trasami do wyboru (dotąd przełączało na auto i po 16 s wracało do auta)
- 425 `jz/patch425.py`, `pwt/t_v425.py`: głos – „pokaż trasę na mapie” (dotąd szukało miejsca „mapie” i wyznaczało do niego trasę),
  w planerze z trasą „pokaż (całą) trasę” / „mapa” – trasa na mapie, „wróć (do planera)”, „otwórz planer”, „zaplanuj trasę”, „nowa trasa”,
  „zmień cel”; samo „wróć” jak „wstecz” (dotąd proponowało jazdę do Wrocławia); „wstecz” mówi, co się stało („Wracam do jazdy.”)
- 426 `jz/patch426.py`, `pwt/t_v426.py`: „Co nowego” (422, 425)
- 427 `jz/patch427.py`, `pwt/t_v427.py`: własne nazwy ulubionych miejsc (ołówek na liście ulubionych) – na liście, w podpowiedziach i w głosie
- 428 `jz/patch428.py`, `pwt/t_v428.py`: planer – „Lista przejazdów” na wybranej trasie: kolejno od startu, rodzaj zabezpieczenia
  (kolory jak na pasku trasy w karcie: czerwony – przejazd, pomarańczowy – bez zapór i świateł), tory, odległość; dotknięcie – tablica
  przejazdu z pociągami
- 429 `jz/patch429.py`, `pwt/t_v429.py`: widok całej trasy – przejazdy na trasie rysowane także po oddaleniu mapy
- 430 `jz/patch430.py`, `pwt/t_v430.py`: „Co nowego” (427–429)
- 431 `jz/patch431.py`, `pwt/t_v431.py`: „Więcej opcji” w planerze pokazuje włączone opcje bez rozwijania (godzina wyjazdu, unikanie dróg);
  za dnia ciemniejszy niebieski (kontrast drobnego napisu – wykrył `pwt/x433axe.py`)
- 432 `jz/patch432.py`, `pwt/t_v432.py`: głos – „nie unikaj autostrad” / „nie omijaj dróg płatnych” zezwalają (dotąd włączały unikanie);
  „omijaj przejazdy kolejowe”, „mniej przejazdów” – opcja „Mniej przejazdów kolejowych”, „przejazdy dozwolone” – wyłączona; bez wyrażeń
  „lookbehind” (pierwsza wersja ich używała – w Safari przed 16.4 cały skrypt by się nie wczytał; zamienione przed testami)
- 433 `jz/patch433.py`, `pwt/t_v433.py`: trasa na mapie z planera – bez przycisku wyszukiwarki (podgląd miejsca nakładał się na podgląd trasy);
  nowy cel głosem – planer z nową trasą i odliczaniem
- `pwt/x433axe.py` (nowe narzędzie): dostępność nowych ekranów (ulubione z ołówkiem, zmiana nazwy, planer z listą przejazdów, trasa na mapie);
  `/tmp/vtest/chain.js` – warunki gałęzi poleceń ze stanem aplikacji (błąd w warunku nie liczy się już jako dopasowanie)
- 434 `jz/patch434.py`, `pwt/t_v434.py`: przeglądarki bez `roundRect` (Safari przed 16 – iOS 15, np. iPhone 6s/7): zastępcza funkcja – dotąd
  nie rysowały się etykiety tras do wyboru, etykiety pogody i pociągi w wybranym wyglądzie; test usuwa `roundRect` przed wczytaniem strony
- 435 `jz/patch435.py`, `pwt/t_v435.py`: podgląd trasy w planerze i nieudane wyznaczenie nowej (głos, „Jedź”, cel bez drogi dojazdu) –
  poprzednia trasa zostaje podglądem (dotąd stawała się trasą prowadzenia; po zamknięciu planera aplikacja prowadziła do niewybranego celu)
- 436 `jz/patch436.py`, `pwt/t_v436.py`: wyszukiwarka – „Dom” i „Praca” na górze listy miejsc (zaparkowane auto nad nimi)
- 437 `jz/patch437.py`, `pwt/t_v437.py`: historia przejazdów – liczba minionych przejazdów kolejowych i czas czekania (nowe wpisy)
- 438 `jz/patch438.py`, `pwt/t_v438.py`: „Co nowego” (431, 432, 436, 437)
- `/tmp/compat.py` → `pwt/compat.py` (nowe narzędzie w `chk.sh`): czy nowa wersja nie dodaje konstrukcji, przy których starsze Safari nie wczyta
  skryptu (lookbehind, flaga /v, bloki „static {”)
- `pwt/x420plan.py`: także nowe polecenia głosowe, obrót ekranu, lista przejazdów (przejazdy na każdej trasie), niezmienniki klasy „planmap”
  i listy przejazdów bez trasy; `pwt/x427look.py`, `pwt/x428look.py`, `pwt/x436look.py` – zrzuty nowych ekranów
- `pwt/t_v426.py`, `pwt/t_v430.py`, `pwt/t_v438.py`, `pwt/t_v442.py`: testy „Co nowego” bez sprawdzania liczby i treści widocznych wpisów
  (nowsze wpisy wypychają starsze z listy siedmiu – w regresji na 438 dwa testy nie przeszły z tego powodu); zostaje porównanie listy
  z danymi `NEWS` i obecność wpisów danej wersji; `pwt/t_v391.py`: kolejność przycisków „Historia i dane” bez wymogu „na samym końcu”
  (po nich doszedł „Wyczyść historię przejazdów”)
- `pwt/t_v378.py`: przyciski ✕ ulubionych wybierane bez ołówka (od 427 w wierszu są dwa przyciski – w regresji na 438 test nie przeszedł
  z tego powodu)
- `pwt/t_v271.py`: bez jednorazowej podpowiedzi o znaku przejazdu (w regresji na 438 zasłoniła sprawdzany komunikat „Brak zapisanego
  parkowania” – powtórzony test przechodził)
- Regresja na 438: 1923/1929 – sześć błędów w samych testach (t_v426, t_v430, t_v378, t_v271, opisane wyżej); po poprawkach testów 24/24;
  dostępność (axe, dzień i noc, także nowe ekrany) bez naruszeń, test długiej jazdy bez błędów

## Wersje 439–448 – historia przejazdów (czyszczenie, ponowna jazda), czytnik ekranu, kopia danych w pliku, zapowiedź przejazdów

- 439 `jz/patch439.py`, `pwt/t_v439.py`: Ustawienia → „Historia i dane” – „Wyczyść historię przejazdów” (liczba podróży, potwierdzenie)
- 440 `jz/patch440.py`, `pwt/t_v440.py`: czytnik ekranu – okienka z komunikatami w niewidocznym obszarze „status” (ogłaszane same, także ten
  sam komunikat drugi raz), opis trasy w planerze jako „status”
- 441 `jz/patch441.py`, `pwt/t_v441.py`: historia przejazdów – dotknięcie podróży (albo Enter) pokazuje jej cel z „Prowadź” (podróże zapisane
  od tej wersji mają położenie celu)
- 442 `jz/patch442.py`, `pwt/t_v442.py`: „Co nowego” (439, 441)
- 443 `jz/patch443.py`, `pwt/t_v443.py`: kopia danych w pliku – „Zapisz kopię danych (plik)” i „Wczytaj kopię danych” (ulubione, dom i praca,
  ostatnie cele, historia, osiągnięcia, ustawienia; bez kodu trybu właściciela, dziennika błędów i stanu bieżącej jazdy); wczytanie
  z pytaniem i datą kopii, potem ponowne uruchomienie; obcy plik – podpowiedź; w szukaniu w ustawieniach także „eksport”, „kopia zapasowa”,
  „przenieś dane”
- 444 `jz/patch444.py`, `pwt/t_v444.py`: „Co nowego” (443)
- `pwt/x441srch.py` (nowe narzędzie): test „małpy” wyszukiwarki – pisanie, podpowiedzi, ulubione (ołówek, ✕, „Cofnij”), ostatnie cele,
  Dom/Praca, zamykanie; niezmienniki: lista ulubionych zgodna z zapisanymi, okno nazwy tylko przy wyszukiwarce
- 445 `jz/patch445.py`, `pwt/t_v445.py`: na początku jazdy z trasą (po „Jedź”) raz zapowiedź przejazdów na trasie („Na trasie są 3 przejazdy
  kolejowe, w tym 1 bez zapór. Pierwszy za 1,6 kilometra.”; krótkie komunikaty – „3 przejazdy kolejowe na trasie.”); bez niej w podglądzie,
  po zmianie trasy w czasie jazdy, gdy trasa nie zaczyna się przy aucie, gdy pierwszy przejazd jest bliżej niż 600 m, bez przejazdów
  i przy wyłączonych komunikatach o pociągach;
  każde ostrzeżenie przerywa zapowiedź od razu
- 446 `jz/patch446.py`, `pwt/t_v446.py`: etykiety tras do wyboru na mapie – obok czasu liczba przejazdów z ikoną pociągu (gdy znana dla
  wszystkich tras; inaczej sam czas)
- 447 `jz/patch447.py`, `pwt/t_v447.py`: „Co nowego” (445, 446)
- 448 `jz/patch448.py`, `pwt/t_v448.py`: widok całej trasy – przejazdy na trasie jako kropki (pełny znak z podpisem tylko do 300 m od auta;
  od 429 najbliższy przejazd do 1,8 km dostawał znak z podpisem nachodzący na etykiety tras); etykiety tras do wyboru omijają kropki,
  auto i szpilkę celu, a gdy nie ma miejsca – leżą nad kropką (dotąd kropka zasłaniała napis); `pwt/x447look.py`, `pwt/x448dbg.py`
- `pwt/t_v443.py`: szukanie w ustawieniach na liście działów (poprawka testu); `pwt/t_v445.py`: odczyty GPS w czasie jazdy w teście
  (zapowiedź czeka na świeży odczyt)
- `pwt/t_v333.py`: „jedź do domu bez autostrad” – liczą się trzy pierwsze odpowiedzi (zaraz po nich może paść pierwsza wskazówka nawigacji;
  w regresji na 448 test raz nie przeszedł z tego powodu, powtórzony trzy razy przechodzi)
- Regresja na 448: 2002/2003 (jedyny błąd – t_v333, opisany wyżej); dostępność (axe, dzień i noc, także nowe ekrany) bez naruszeń,
  test długiej jazdy bez błędów; testy „małpy”: planer (z nowymi akcjami), ogólny, wyszukiwarka – bez błędów

## Wersje 449–452 – „jakie przejazdy na trasie”, przełącznik zapowiedzi, pełniejsza kopia danych

- 449 `jz/patch449.py`, `pwt/t_v449.py`: głos – „jakie przejazdy na trasie”, „lista przejazdów”, „przejazdy przed nami”: ile przejazdów
  zostało i trzy najbliższe (odległość, rodzaj zabezpieczenia); „ile przejazdów” – jak dotąd sama liczba; przykład w pomocy głosowej
- 450 `jz/patch450.py`, `pwt/t_v450.py`: „Głos i dźwięk” – przełącznik „Na początku jazdy: ile przejazdów na trasie” (domyślnie włączony)
- 451 `jz/patch451.py`, `pwt/t_v451.py`: kopia danych – także zapisane przejazdy (ślady GPS) i przejechane ulice (przy wczytaniu dołączane
  do tych z telefonu); wczytuje też kopię z „Eksport ustawień” (diagnostyka)
- 452 `jz/patch452.py`, `pwt/t_v452.py`: „Co nowego” (449–451)

Regresja na wersji 452: 2031/2031 (229 testów), axe (x281axe, x433axe – dzień i noc): bez naruszeń; przejazd całej trasy (x266soak): 0 błędów.
Nie testowano na prawdziwym telefonie.
## Wersje 453–459 – godziny i możliwe pociągi na liście przejazdów, pytania głosowe o najbliższy przejazd

- 453 `jz/patch453.py`, `pwt/t_v453.py`: planer – „Lista przejazdów”: przy każdym przejeździe przybliżona godzina przejazdu (od wybranej
  godziny wyjazdu albo od teraz), odświeżana co 30 s i po otwarciu planera; przejazd już minięty – bez godziny; opis wiersza dla czytnika
  z godziną (`t_v428` dopasowany do nowego układu wiersza)
- 454 `jz/patch454.py`, `pwt/t_v454.py`: „Lista przejazdów” – „możliwy pociąg ok. HH:MM” przy przejazdach z prognozy trasy (te same co
  w zdaniu „możliwy pociąg przy N przejazdach”); prognoza i lista od nowa co 30 s; prognoza pomija przejazdy już minięte
- 455 `jz/patch455.py`, `pwt/t_v455.py`: głos – „ile do przejazdu”, „jak daleko do przejazdu”, „kiedy / o której będę na przejeździe”
  (odległość, godzina, możliwe czekanie) i „czy będę czekać na przejeździe”, „czy zdążę przed pociągiem”, „czy przejazd będzie
  zamknięty” (zawsze odpowiedź o pociągu); dotąd „ile do przejazdu” podawało liczbę przejazdów, a „jak daleko do przejazdu” – odległość do celu
- 456 `jz/patch456.py`, `pwt/t_v456.py`: tablica przejazdu otwarta z listy w planerze – „Będziesz tu ok. HH:MM (według trasy)”,
  przy możliwym pociągu ten sam pociąg w zdaniu i wyróżniony na liście; zostaje po odświeżeniu tablicy
- 457 `jz/patch457.py`, `pwt/t_v457.py`: tablica przejazdu w czasie jazdy – z „Przed nami” i z mapy (przejazd na trasie przed autem): „Będziesz tu
  ok. HH:MM (według trasy)”, przy możliwym czekaniu ten sam pociąg co na liście „Przed nami”, wyróżniony; dotknięcie na mapie w planerze –
  jak z „Listy przejazdów”; poprawki: tablica pociągu otwarta po tablicy przejazdu nie wraca po 10 s do tablicy przejazdu; w widoku całej
  trasy i na „trasie na mapie” kropki przejazdów na trasie da się dotknąć (dotąd nic się nie działo), a nienarysowanych wtedy pociągów – nie
- 458 `jz/patch458.py`, `pwt/t_v458.py`: dopracowanie wyglądu po przeglądzie ekranów (`pwt/x459sweep.py`, `pwt/x_icgap.py`): „Pokaż trasę
  na mapie” – u góry „3 przejazdy na trasie”, „bez zapór: 1 · możliwy pociąg przy 1 przejeździe” (zamiast „0 przejazdów kolejowych – w pobliżu”
  albo pierwszej wskazówki), po powrocie – zwykły pasek; odstęp ikony w przycisku „Pokaż trasę na mapie”; Samochód – kłódka modelu z odstępem,
  lakiery zablokowane z ikoną kłódki zamiast emoji, polskie nazwy lakierów dla czytnika ekranu i aria-pressed; Osiągnięcia – ikony zamiast ✅ / 🔒
- 459 `jz/patch459.py`, `pwt/t_v459.py`: „Co nowego” (453–458)

Regresja na wersji 459: 2101/2101 (236 testów), axe (x281axe, x433axe – dzień i noc): bez naruszeń; przejazd całej trasy (x266soak): 0 błędów
(1 złapany: brak połączenia z serwerem adresów w środowisku testowym). Nie testowano na prawdziwym telefonie.

## Wersje 460–464 – godzina wyjazdu omijająca pociągi, zapowiedź możliwego czekania, przejazdy zamykane o tej porze

- 460 `jz/patch460.py`, `pwt/t_v460.py`: ustawienia – „Tryb HUD”, „Zapamiętaj miejsce parkowania”, „Pokaż zaparkowane auto” bez pojedynczych
  ikon (pozostałe wiersze tych list ich nie mają – lista była nierówna)
- 461 `jz/patch461.py`, `pwt/t_v461.py`: planer – przy „wyjazd za ok. 8 min omija je wg rozkładu” (8 min i więcej; bliższy wyjazd planer liczy jako
  „teraz”) przycisk „Ustaw wyjazd na HH:MM”: ustawia
  godzinę wyjazdu, trasa i prognoza liczą się od nowa
- 462 `jz/patch462.py`, `pwt/t_v462.py`: zapowiedź na początku jazdy – „Według rozkładu możliwe czekanie na przejeździe za …” (przy pierwszym –
  „…już na pierwszym.”, przy jedynym – „Według rozkładu możliwe czekanie.”), jak „możliwe czekanie” na liście „Przed nami”
- 463 `jz/patch463.py`, `pwt/t_v463.py`: „Lista przejazdów” – przy przejeździe, który według statystyk z telefonu bywa zamknięty o tej porze,
  dopisek „bywa zamknięty o tej porze” (także dla czytnika); w zdaniu nad listą poprawna odmiana („1 z nich bywa zamknięty”, „2 z nich bywają
  zamknięte”)
- 464 `jz/patch464.py`, `pwt/t_v464.py`: „Co nowego” (461–463)

## Wersje 465–467 – „Przed nami” z przejazdami zamykanymi o tej porze, „kiedy najlepiej wyjechać”

- 465 `jz/patch465.py`, `pwt/t_v465.py`: „Przed nami” – przy przejeździe, który według statystyk z telefonu bywa zamknięty o tej porze, dopisek
  „bywa zamknięty o tej porze” (po rodzaju zabezpieczenia i godzinie), jak na liście przejazdów w planerze
- 466 `jz/patch466.py`, `pwt/t_v466.py`: głos – „kiedy najlepiej wyjechać”, „o której wyjechać”, „kiedy ruszamy”: według prognozy trasy
  w planerze – możliwy pociąg przy N przejazdach i o ile przesunąć wyjazd, albo brak pociągów pasażerskich; bez celu, w jeździe, bez przejazdów,
  bez rozkładu i przy wyjeździe za więcej niż 2 h – osobne odpowiedzi; przykład w pomocy głosowej
- 467 `jz/patch467.py`, `pwt/t_v467.py`: „Co nowego” (465, 466)

Regresja na wersji 467 (wersje 460–467 razem): 2153/2155 (243 testy) – t_v456 (porównanie godzin bez tolerancji minuty – poprawione w teście)
i t_v243 (czas wczytywania kafelków; po powtórzeniu 31/31 ×2); axe (x281axe, x433axe – dzień i noc): bez naruszeń; przejazd całej trasy
(x266soak): 0 błędów. Nie testowano na prawdziwym telefonie.

## Wersje 468–470 – czytelniejsze statystyki przejazdów i karta awarii

- 468 `jz/patch468.py`, `pwt/t_v468.py`: Statystyki przejazdów kolejowych – rodzaj przejazdu („Najgorszy: przejazd z zaporami”) zamiast
  współrzędnych, na końcu odległość od auta; dotknięcie (i Enter) pokazuje przejazd w aplikacji (mapa i tablica; w czasie jazdy – tablica) zamiast
  OpenStreetMap w przeglądarce; „Obserwowane i ukryte przejazdy” – „pokaż” / „usuń” dostępne z klawiatury (role=button)
- 469 `jz/patch469.py`, `pwt/t_v469.py`: karta „Awaria przejazdu” jak „Gdzie jestem” – współrzędne w ramce z podpisem, rodzaj i odległość,
  przyciski z ikonami
- 470 `jz/patch470.py`, `pwt/t_v470.py`: „Co nowego” (468)
- narzędzia: `pwt/x468long.py` (kilka jazd z rzędu – pamięć JS i DOM, błędy złapane); `pwt/x459sweep.py` także poziomo (np. 844x390)

Regresja na wersji 470: 2175/2175 (247 testów); axe (x281axe, x433axe, x470axe – dzień i noc): bez naruszeń poza starszym kolorem odnośników
„pokaż” / „usuń” na liście obserwowanych w nocy (do poprawki w następnej wersji); przejazd całej trasy (x266soak): 0 błędów; kilka jazd z rzędu
(x468long): pamięć stała, bez błędów. Nie testowano na prawdziwym telefonie.

## Wersje 471–473 – przyjazd na godzinę, poprawki wąskiego ekranu

- 471 `jz/patch471.py`, `pwt/t_v471.py`: planer – „Przyjazd na godzinę” (Więcej opcji): wyjazd = przyjazd − czas jazdy − 5 min (czas jazdy drugi raz
  dla tej godziny wyjazdu – korki); „Wyjedź o …, żeby być ok. … (5 min zapasu)”, „Wyjedź teraz…”, „Nie zdążysz na … – wyjeżdżając teraz, dojedziesz
  ok. …”; prognoza pociągów i lista przejazdów od tej godziny; przyjazd i wyjazd wykluczają się; miniona godzina przyjazdu – bez znaczenia;
  przy przyjeździe na godzinę bez przycisku „Ustaw wyjazd na …”
- 472 `jz/patch472.py`, `pwt/t_v472.py`: „Zgłoś zdarzenie” przy 320 px – prawa kolumna kafelków wychodziła poza ekran (kolumny minmax(0,1fr),
  do 340 px ikona nad napisem; w poziomie – trzy kolumny jak dotąd); „pokaż” / „usuń” na liście obserwowanych w kolorze motywu (w nocy kontrast
  3,5:1 → ok. 6,8:1); znalezione przez `pwt/x470ovf.py` (tekst ucięty / poza ekranem) i `pwt/x470axe.py`
- 473 `jz/patch473.py`, `pwt/t_v473.py`: „Co nowego” (471)

## Wersje 474–476 – przyjazd od ustawionej godziny wyjazdu, „jutro” tylko przy odległej godzinie

- 474 `jz/patch474.py`, `pwt/t_v474.py`: trasa z planera przed „Jedź” (np. „Pokaż trasę na mapie”) z godziną wyjazdu albo przyjazdem na godzinę –
  dolny pasek i głos „ile do celu” podają przyjazd od godziny wyjazdu (dotąd zawsze od teraz, inaczej niż karty tras); w jeździe – od teraz
- 475 `jz/patch475.py`, `pwt/t_v475.py`: tablica przejazdu – dzień („jutro”, data) przy „Będziesz tu ok. …” tylko, gdy do tej chwili jest co najmniej
  6 h (tuż przed północą było „Będziesz tu jutro ok. 00:05”); testy t_v453, t_v456, t_v457, t_v461 – porównania godzin także przez północ
- 476 `jz/patch476.py`, `pwt/t_v476.py`: „Co nowego” (474)

Regresja na wersji 476 (wersje 471–476 razem): 2212/2212 (253 testy); axe (x281axe, x433axe, x470axe, x476axe – dzień i noc): nowe ekrany bez
naruszeń, w „Więcej opcji” dwa starsze (pole „Godzina wyjazdu” tylko z podpowiedzią, lista „Silnik spalinowy / elektryczne” bez nazwy) – do
poprawki w następnej wersji; przejazd całej trasy (x266soak): 0 błędów. Nie testowano na prawdziwym telefonie.

## Wersje 477–479 – nazwy pól dla czytnika, „chcę być na 8:00”

- 477 `jz/patch477.py`, `pwt/t_v477.py`: „Więcej opcji” – nazwy dla czytnika ekranu: „Godzina wyjazdu”, „Rodzaj napędu” (dotąd bez nazwy), pola baku /
  baterii, spalania / zużycia i stanu (nazwy zostają po wpisaniu liczby, zmieniają się z rodzajem napędu); axe w „Więcej opcji” bez naruszeń
- 478 `jz/patch478.py`, `pwt/t_v478.py`: głos – „chcę być na 8:00”, „muszę dojechać na 7:30”, „przyjazd na 9:15” (także z dwukropkiem zamienionym
  na spację przez rozpoznawanie mowy): ustawia „Przyjazd na godzinę” i mówi, o której wyjechać; miniona godzina – jutro; niemożliwa – prośba
  o powtórzenie; bez celu i w jeździe – osobne odpowiedzi; przykład w pomocy głosowej
- 479 `jz/patch479.py`, `pwt/t_v479.py`: „Co nowego” (478)

Regresja na 479: 2231/2231 (bez błędów); axe 4×(dzień/noc) bez naruszeń; soak: 0 błędów.

## Wersje 480–487 – dokładniejsza prognoza pociągów, pora wyjazdu omijająca pociąg, „czy zdążymy”, ostrzeżenie o spóźnieniu

- 480 `jz/patch480.py`, `pwt/t_v480.py`: prognoza pociągów na trasie i „Przed nami” / pytania głosem – wszystkie pociągi z 3 godzin
  (dotąd 8 najbliższych: na ruchliwej linii pociąg przy dalekim przejeździe był „niewidoczny” i wychodziło „brak pociągów”);
  `xDepartures(c, n)` – tablica przejazdu nadal 8; przejazd, do którego dojedziemy po końcu rozkładu (3 h) – poza prognozą, zdanie mówi
  „… przy N najbliższych przejazdach”, głos – „Prognoza obejmuje N najbliższych przejazdów”; „wyjazd za ok. X min omija je” tylko gdy
  wszystkie przejazdy są w zasięgu rozkładu (dotąd fałszywe „omija je” przy pociągu na skraju rozkładu)
- 481 `jz/patch481.py`, `pwt/t_v481.py`: zaplanowany wyjazd – „wyjazd o 7:35 (3 min później / wcześniej) omija je wg rozkładu”
  i przycisk „Ustaw wyjazd na 7:35” (najbliższa pora: ±3, ±5, ±8, ±10, ±15, +20, +30 min; nie bliżej niż za 6 min); przy „Przyjazd
  na godzinę” – tylko wcześniej (później to spóźnienie), bez przycisku; głosem „kiedy najlepiej wyjechać” – „Wyjazd o 7:35 je omija.”
- 482 `jz/patch482.py`, `pwt/t_v482.py`: głos w czasie jazdy „chcę być na 8:00” – „Zdążymy – na miejscu będziemy około 7:52,
  8 minut przed czasem.”, „Będzie na styk…”, „Nie zdążymy – …, 6 minut po czasie.”, „Jest już po 8:00. Na miejscu będziemy około …”
  (godziny i minuty przy dużej różnicy; przyjazd jak w „ile do celu”); planer się nie otwiera; `t_v478` – nowe oczekiwanie
- 483 `jz/patch483.py`, `pwt/t_v483.py`: „Co nowego” (480–482)
- 484 `jz/patch484.py`, `pwt/t_v484.py`: „Enter” w polu celu (szukanie trwa) i zaraz ✕ albo „Wstecz” – wynik nie wybiera już celu
  i nie wyznacza trasy przy schowanym planerze (dotąd zostawał podgląd trasy bez planera i bez przycisku planowania – znalezione przez
  `x420plan.py`, ziarno 94); spóźnione podpowiedzi też się nie pokazują
- 485 `jz/patch485.py`, `pwt/t_v485.py`: przyjazd na godzinę w czasie jazdy – „Uwaga: dojedziemy około 8:06 – 6 minut po czasie.”
  (i krótko na ekranie) od 3 min spóźnienia, potem co kolejne 10 min, po powrocie na czas od nowa; spóźnienie znane już przy starcie
  albo podane w odpowiedzi na „chcę być na …” – bez ostrzeżenia; godzina z „Przyjazd na godzinę” albo z polecenia w jeździe; inny cel
  (dalej niż 1,5 km) i koniec jazdy – bez ostrzeżeń
- 486 `jz/patch486.py`, `pwt/t_v486.py`: głos – „czy zdążymy na 8:00”, „czy zdążę na 7 30”, „czy będziemy na miejscu przed 9”,
  „czy dojedziemy do 9:15” (dotąd „Nie rozumiem”) – jak „chcę być na …”; pytania o pociąg na przejeździe bez zmian; przykład w pomocy
- 487 `jz/patch487.py`, `pwt/t_v487.py`: „Co nowego” (485–486)
- `pwt/x487look.py`: zrzuty zdania z podpowiedzią pory wyjazdu i przyciskiem (320/390 px, dzień/noc, przyjazd na godzinę)

Regresja na 487: 2310/2310 (bez błędów); axe 4×(dzień/noc) bez naruszeń (jedno przejściowe – pomiar w trakcie pojawiania się okna „Co nowego”; narzędzia axe czekają teraz na koniec animacji); soak: 0 błędów; małpki x420plan (ziarna 52, 94) i x379monkey (28) – po poprawce 484 bez naruszeń.

## Wersje 488–503 – plan na jutro, godzina wyjazdu i przyjazdu głosem, jedna godzina przyjazdu, podgląd trasy w planerze

- 488 `jz/patch488.py`, `pwt/t_v488.py`: dzień przy godzinach z planera – `dayPfx(d, głosem)`: tylko co najmniej 6 h od teraz (jak na tablicy
  przejazdu), „jutro ” albo „27.12 ” (głosem „27 grudnia ”): „Wyjedź jutro o 07:34, żeby być ok. 08:00”, „Prognoza na jutro 08:00”, dolny
  pasek „przyjazd jutro 07:55”, „ile do celu” – „Przyjazd jutro o …”; głos: „chcę być jutro na 9:00”, „jutro chcę być na …”, „przyjazd jutro
  na 9:15”, „czy zdążę jutro na 8” (dotąd „Nie rozumiem” albo dzisiejsza godzina); po północy do 4:00 „jutro” to ten ranek
- 489 `jz/patch489.py`, `pwt/t_v489.py`: komunikat o spóźnieniu (485) – ikona zegara w kolorze ostrzeżenia zamiast znaku ⏰ w tytule;
  godziny w treści ze spacją nierozdzielającą („cel 08:00” bez łamania wiersza; `t_v485` – oba zapisy)
- 490 `jz/patch490.py`, `pwt/t_v490.py`: głos – „O której wyjechać, żeby być na 8:00?”, „kiedy wyjechać, żeby zdążyć na 8”, „o której
  muszę wyjechać, żeby być na miejscu o 9:30” (dotąd prognoza pociągów bez tej godziny albo „Nie rozumiem”) – jak „chcę być na …”;
  „kiedy najlepiej wyjechać” bez godziny – nadal prognoza; przykład w pomocy głosowej
- 491 `jz/patch491.py`, `pwt/t_v491.py`: „Co nowego” (488, 490)
- 492 `jz/patch492.py`, `pwt/t_v492.py`: godzina wyjazdu głosem – „wyjazd o 7:30”, „wyjeżdżam jutro o 7”, „ruszamy o 8 15”, „wyjazd za
  20 minut”, „wyjazd za pół godziny”, „wyjazd teraz”, „usuń godzinę wyjazdu”, „bez godziny przyjazdu” (dotąd „Nie rozumiem”):
  „Wyjazd o 07:30 – na miejscu około 07:55.”; godzina za mniej niż 5 min – jak teraz; bez celu i w jeździe – osobne odpowiedzi;
  przykład w pomocy głosowej
- 493 `jz/patch493.py`, `pwt/t_v493.py`: planer – godzina wyjazdu z planu minęła (planer otwarty, bez „Jedź”): trasa i prognoza same od teraz
  („Wyjedź o 7:34…” → „Wyjedź teraz…” albo „Nie zdążysz…”); co 30 s (dotąd przy zaplanowanym wyjeździe nic się nie odświeżało)
  i po otwarciu planera; jedno przeliczenie
- 494 `jz/patch494.py`, `pwt/t_v494.py`: „czy zdążymy” w jeździe i ostrzeżenie o spóźnieniu – godzina przyjazdu zaokrąglona do minuty
  tak samo jak różnica (dotąd „około 08:01, 2 minuty po czasie” przy celu 8:00 – znalezione w przeglądzie pomocy głosowej `x394vhelp.py`)
- 495 `jz/patch495.py`, `pwt/t_v495.py`: „Co nowego” (492–493)
- `pwt/x420plan.py`: nowe polecenia głosowe w losowych próbach (486–492)
- 496 `jz/patch496.py`, `pwt/t_v496.py`: „kiedy najlepiej wyjechać” / „o której wyjechać” przy „Przyjazd na godzinę” – najpierw godzina
  wyjazdu z planera („Wyjedź o 07:34, żeby być na 08:00.”, „Wyjedź teraz…”, „Nie zdążysz…”), potem prognoza „Według rozkładu wtedy …”;
  bez „możesz jechać od razu” i bez rady „Wyjazd za około X minut je omija” (później – spóźnienie)
- 497 `jz/patch497.py`, `pwt/t_v497.py`: jedna godzina przyjazdu – dolny pasek (także przystanek po drodze), „ile do celu”, „czy zdążymy”
  i ostrzeżenie o spóźnieniu zaokrąglają do minuty (dotąd pasek i „ile do celu” obcinały sekundy – minuta wcześniej niż „czy zdążymy”)
- 498 `jz/patch498.py`, `pwt/t_v498.py`: „ile do celu” w czasie jazdy z godziną celu – „Przyjazd o 07:52 – 8 minut przed czasem.”,
  „… – 6 minut po czasie.”, „… – na styk.”; godzina dla innego celu – bez dopisku
- 499 `jz/patch499.py`, `pwt/t_v499.py`: trasa wyznaczona od nowa w otwartym planerze bez trasy – głosem („chcę być na …”, „wyjazd o …”),
  zamianą startu i celu, wyborem godziny w „Porównaj godziny wyjazdu” – jest podglądem: zamknięcie planera ją porzuca (dotąd zostawała
  jak trasa w czasie jazdy, bez „Jedź”; „wyjazd o …” mówiło wtedy „Nie udało się wyznaczyć trasy.” – znalezione w `x394vhelp.py`);
  podgląd trasy z wybranego startu zostaje sobą (pierwsza wersja poprawki robiła z niego podgląd planera – `x420plan.py`, ziarna 97 i 98:
  „podgląd przy schowanym planerze”; poprawione przed publikacją); „wyjazd o …” odpowiada według wyniku wyznaczania trasy
- 500 `jz/patch500.py`, `pwt/t_v500.py`: „Co nowego” (496, 498)
- 501 `jz/patch501.py`, `pwt/t_v501.py`: głos – „czy zdążymy?”, „czy się spóźnimy?”, „ile mamy zapasu?”, „czy zdążę na czas?” (bez godziny;
  dotąd „Nie rozumiem”): w jeździe według godziny celu („Zdążymy na 08:00 – na miejscu będziemy około 07:52, 8 minut przed czasem.”),
  w planerze według „Przyjazd na godzinę” („Zdążysz, jeśli wyjedziesz o 07:34 – na 08:00 z pięciominutowym zapasem.”); bez godziny –
  „Nie ma ustawionej godziny przyjazdu. Powiedz na przykład: chcę być na 8:00.”; „czy zdążę przed pociągiem” – bez zmian
- 502 `jz/patch502.py`, `pwt/t_v502.py`: „Co nowego” (501)
- 503 `jz/patch503.py`, `pwt/t_v503.py`: godzina przyjazdu na kartach tras w planerze, w podglądzie trasy („odjazd teraz → …”) i w „Nie
  zdążysz … dojedziesz ok. …” zaokrąglona do minuty (`hmR`) – jak dolny pasek od 497 (po 497 karta mogła pokazać minutę wcześniej niż pasek);
  `t_v411` – tolerancja ±1 min w obie strony

Regresja na 503: 2433/2436 – dwa testy do poprawy po stronie testu: t_v400 (oczekiwana godzina na karcie liczona z obcięciem sekund, od 503 zaokrąglenie) i t_v456 (odczyt wiersza listy sprzed 10 s – na granicy minuty ±1); po poprawce oba przechodzą (4/4, 9/9). axe 4×(dzień/noc) bez naruszeń; soak: 0 błędów; małpki x420plan (ziarna 95–98) i x379monkey (29, 30) bez naruszeń; x394vhelp – tylko znane „Kraków”.

## Wersje 504–513 – ✕ przy godzinach w „Więcej opcji”, kolor godziny przyjazdu

- 504 `jz/patch504.py`, `pwt/t_v504.py`: „Więcej opcji” – przyciski ✕ przy „Godzina wyjazdu” i „Przyjazd na godzinę” („Usuń godzinę
  wyjazdu/przyjazdu”, 40×40 px), widoczne tylko z wpisaną godziną (także wpisaną bez zdarzeń – przez `moreSum`): czyszczą pole, trasa od
  nowa; fokus na „Więcej opcji” (nie na polu – w niektórych telefonach otwierałoby wybór daty)
- 505 `jz/patch505.py`, `pwt/t_v505.py`: dolny pasek w jeździe z godziną celu („Przyjazd na godzinę” albo „chcę być na …”, ten sam cel) –
  godzina przyjazdu zielona (zdążymy, także na styk), czerwona przy spóźnieniu od 2 min; kontrast ≥ 4,5 w dzień i w nocy; tekst bez zmian
- 506 `jz/patch506.py`, `pwt/t_v506.py`: „Co nowego” (504–505)
- 507 `jz/patch507.py`, `pwt/t_v507.py`: tablica przejazdu otwarta z listy przejazdów w planerze – godziny na liście od razu odświeżone
  (dotąd co 30 s – lista mogła pokazać minutę wcześniej niż „Będziesz tu ok. …”; `t_v456` – tolerancja ±1 min przy odczycie sprzed otwarcia)
- 508 `jz/patch508.py`, `pwt/t_v508.py`: wznowienie trasy po odświeżeniu strony (np. gdy telefon zamknął aplikację w tle) – także godzina
  celu: zapis w „resume” (z ostrzegania – zapis przy pierwszym sprawdzeniu nowej godziny – albo z „Przyjazd na godzinę”), „Wznowić
  trasę?” – „Do: … · na 08:00”, po „Wznów” godzina celu wraca (ostrzeżenia o spóźnieniu, „czy zdążymy”, kolor na pasku)
- 509 `jz/patch509.py`, `pwt/t_v509.py`: „Co nowego” (508)
- 510 `jz/patch510.py`, `pwt/t_v510.py`: godzina przyjazdu taka sama jak na dolnym pasku (zaokrąglona do minuty) także w „Przed nami”
  („przyjazd ok. …” celu i przystanku), w udostępnianiu przyjazdu i pozycji oraz u odbiorcy śledzenia dojazdu (po 497 lista
  i udostępnianie mogły podać minutę wcześniej niż pasek)
- 511 `jz/patch511.py`, `pwt/t_v511.py`: kolor godziny przyjazdu (505) także z przystankiem po drodze („przystanek … · cel HH:MM”);
  `goalT()` – godzina celu w czasie jazdy (ostrzeganie albo „Przyjazd na godzinę”), `goalSpan()` – kolor
- 512 `jz/patch512.py`, `pwt/t_v512.py`: „Przed nami” – przy celu podróży z godziną celu: „przyjazd ok. 07:52 · 8 min zapasu”,
  „· 6 min po czasie”, „· na styk”, „· 1 h 15 min zapasu”; przystanki po drodze – bez zmian
- 513 `jz/patch513.py`, `pwt/t_v513.py`: „Co nowego” (512)

Regresja na 513: 2507/2507 (bez błędów); axe 4×(dzień/noc) bez naruszeń; soak: 0 błędów; małpki x420plan (ziarno 99 – 660 s także na 503, czyli kolejność kroków, nie spowolnienie) i x379monkey (31) bez naruszeń.

## Wersje 514–520 – pomoc głosowa: grupa „Godzina wyjazdu i przyjazdu”, przyjazd na czas na mecie i w historii

- 514 `jz/patch514.py`, `pwt/t_v514.py`: pomoc głosowa – nowa grupa „Godzina wyjazdu i przyjazdu” (druga): „Chcę być na 8:00”, „O której
  wyjechać, żeby być na 8:00?”, „Wyjazd o 7:30”, „Wyjazd teraz”, „Kiedy najlepiej wyjechać?”, „Czy zdążymy?”, „Ile mamy zapasu?” – dotąd
  rozrzucone po trzech grupach („Dokąd jechać” urosła do 11 przykładów); bez powtórzeń; `t_v486`, `t_v490`, `t_v492` – nowe miejsce
- 515 `jz/patch515.py`, `pwt/t_v515.py`: koniec jazdy z godziną celu – w opisie przyjazdu „Jesteśmy u celu · 8 min przed czasem”
  (albo „· 6 min po czasie”, „· na czas”), w historii przejazdów „· na 08:00: 8 min przed czasem” (zapis `g`, `gl` w „hist”)
- 516 `jz/patch516.py`, `pwt/t_v516.py`: „Co nowego” (514–515)
Długa jazda (`x468long.py`, 4 przejazdy) na 513: sterta 50–53 MB po pierwszym przejeździe, DOM stały, 0 błędów; przegląd zrzutów
(`x459sweep.py`, 320/390 px, dzień/noc) – bez nowych usterek.
- 517 `jz/patch517.py`, `pwt/t_v517.py`: „Przyjazd na godzinę” w czasie jazdy tylko, gdy pasuje do tej jazdy (najwyżej 3 h po przewidywanym
  przyjeździe; `arrByT()`): zostawiona w planerze godzina na jutro nie daje już „15 godzin i 49 minut przed czasem” w „czy zdążymy”, koloru
  na pasku ani zapasu w „Przed nami” (znalezione w `x394vhelp.py`); godzina podana głosem w jeździe – zawsze

## Wersje 518–520 – meta i podsumowanie tygodnia z godziną przyjazdu

- 518 `jz/patch518.py`, `pwt/t_v518.py`: komunikat głosowy na mecie z godziną celu – „Dojechaliśmy do celu – 8 minut przed czasem.”,
  „– 6 minut po czasie”, „– na czas” (nagrany klip – bez zmian)
- 519 `jz/patch519.py`, `pwt/t_v519.py`: „Podsumowanie tygodnia” (osiągnięcia) – „Przyjazdy na godzinę: 4 z 5 na czas” (historia przejazdów,
  ostatnie 7 dni, wpisy z godziną celu; „na czas” – najwyżej minuta po czasie)
- 520 `jz/patch520.py`, `pwt/t_v520.py`: „Co nowego” (518–519)

Regresja na 520: 2549/2550 – t_v456 na granicy minuty (wiersz listy odczytany przed otwarciem tablicy); po poprawce testu (odczyt po otwarciu – od 507 wiersz odświeża się razem z tablicą) 9/9 dwa razy. axe 4×(dzień/noc) bez naruszeń; soak: 0 błędów; małpki x420plan (100) i x379monkey (32) bez naruszeń.

## Wersje 521–523 – głos bez internetu i pytania o przyjazd

- 521 `jz/patch521.py`, `pwt/t_v521.py`: sama nazwa miejsca głosem („Kraków”) bez internetu – „Nie mogę teraz wyszukać „Kraków” – brak
  połączenia z internetem.” (dotąd „Nie rozumiem…”, jakby polecenie było złe); z internetem – po staremu („Jechać do: Kraków?”)
- 522 `jz/patch522.py`, `pwt/t_v522.py`: „kiedy dojedziemy”, „o której dojedziemy”, „za ile dojedziemy”, „daleko jeszcze”, „godzina
  przyjazdu”, „o której przyjazd” – jak „ile do celu” (dotąd „Nie rozumiem”); „jaka jest godzina przyjazdu” – dotąd podawała obecną godzinę;
  „za ile będziemy na przejeździe” – jak „kiedy będę na przejeździe”; pytania z „przejazd” nie trafiają już do „ile do celu”
- 523 `jz/patch523.py`, `pwt/t_v523.py`: „Co nowego” (522)
Małpki na 520: x420plan 101–106, x379monkey 33–35 (wyjścia – „Wstecz” na początku historii, jak w telefonie), x441srch 10–11 – bez błędów
i naruszeń.

## Wersje 524–535 – głos: brakujące polecenia, słońce, statystyki, odległość; ustawienia od góry; „jutro” przy zmianie czasu

- 524 `jz/patch524.py`, `pwt/t_v524.py`: „stop”, „przestań”, „wystarczy”, „cicho” – przerywają bieżący komunikat (bez wyciszania);
  „włącz dźwięk” – jak „włącz głos”; „pokaż mapę”, „wróć do mapy”, „mapa” poza planerem – zamyka otwarte okna (dotąd „Nie rozumiem”)
- 525 `jz/patch525.py`, `pwt/t_v525.py`: ustawienia otwierają się na początku listy – kod przewinięcia do góry stał od wersji 283 za
  komentarzem „//” w tej samej linii i się nie wykonywał (przegląd całego pliku: jedyne takie miejsce)
- 526 `jz/patch526.py`, `pwt/t_v526.py`: „zatankuj”, samo „do domu” / „do pracy” / „dom” / „praca” (bez adresu i z ulubionym „Dom” –
  nadal ulubione), „jak szybko jedziemy”, „jak długo jeszcze”, powitania („cześć”, „dzień dobry”), samo „dodaj przystanek” – podpowiedź
- 527 `jz/patch527.py`, `pwt/t_v527.py`: „objazd”, „zmień trasę”, „pokaż alternatywy” – inne trasy; „stop nawigacja” – koniec trasy;
  „powiększ”, „bliżej”, „pomniejsz” – mapa; „pokaż przejazdy” – przejazdy na trasie
- 528 `jz/patch528.py`, `pwt/t_v528.py`: „wznów trasę” – przerwana trasa (jak „Wznów” w okienku, także po jego zniknięciu); samo
  „ostatni cel”; „historia” / „pokaż historię” – lista przejazdów
- 529 `jz/patch529.py`, `pwt/t_v529.py`: „kiedy zachód słońca?”, „kiedy się ściemni?”, „ile jeszcze będzie jasno?” (dotąd czas dojazdu),
  „wschód słońca” – z położenia auta (te same obliczenia co tryb nocny); test porównuje z biblioteką astral (±2 min) przy ustawionym zegarze
- 530 `jz/patch530.py`, `pwt/t_v530.py`: „ile dziś przejechaliśmy?”, „statystyki”, „przebieg” – kilometry dziś / w tygodniu / razem;
  „osiągnięcia”, „nagrody” – ekran osiągnięć
- 531 `jz/patch531.py`, `pwt/t_v531.py`: pomoc głosowa – „Stop”, „Pomniejsz”, „Objazd”, „Wznów trasę”; grupa „Statystyki i dzień”
- 532 `jz/patch532.py`, `pwt/t_v532.py`: „Więcej opcji” – „jutro” przy godzinie wyjazdu i przyjazdu z kalendarza (dotąd „teraz + 24 h”: w noc
  zmiany czasu przez godzinę jutrzejsza godzina pokazywała się z datą)
- 533 `jz/patch533.py`, `pwt/t_v533.py`: „jak daleko do Krakowa?”, „ile do Opola?”, „ile kilometrów do domu?” – odległość w linii prostej
  z nazwą znalezionego miejsca (dotąd „jak daleko do …” podawało czas dojazdu do bieżącego celu, nawet innego); cel trasy – czas dojazdu;
  „ile do skrętu” – najbliższy manewr; „ile do końca trasy” – jak „ile do celu”
- 534 `jz/patch534.py`, `pwt/t_v534.py`: tablica przejazdu i tablica pociągu – nazwy pociągów i kierunków (z rozkładu jazdy i danych
  na żywo) wstawiane jako tekst (znaki „&”, „<”, „>” zamieniane, jak nazwy miejsc w innych oknach); lista głosów – też; przegląd
  wszystkich wstawień HTML: dane zewnętrzne trafiały do HTML tylko w tych trzech miejscach
- 535 `jz/patch535.py`, `pwt/t_v535.py`: „Co nowego” (524, 526–530, 533)
Zmienione testy: `t_v310` i `t_v362` – „dzień dobry” od wersji 526 to powitanie („Dzień dobry! Powiedz na przykład…”), nie „Nie rozumiem”;
w `t_v362` dopasowanie wyniku wyszukiwania do wypowiedzi sprawdza teraz fraza „piękny dzień”.
Przegląd fraz ze wszystkich starszych testów (242) – pierwsza pasująca gałąź poleceń w wersji 523 i 534: zmiany tylko tam, gdzie dotąd było
„Nie rozumiem” albo gałąź ta sama (rozszerzona), oraz „ile do celu” (nowa gałąź z tą samą odpowiedzią).

## Wersje 536–539 – wyszukiwarka: odległości i dzień parkowania; odporność na uszkodzone dane

- 536 `jz/patch536.py`, `pwt/t_v536.py`: wyszukiwarka – przy ulubionych, domu i pracy, zaparkowanym aucie i ostatnich celach odległość od
  auta w linii prostej („160 m”, „1,6 km”, „21 km”), na końcu wiersza, przed ołówkiem i ✕; test w dzień i w nocy (kontrast ≥ 4,5), 320 px
- 537 `jz/patch537.py`, `pwt/t_v537.py`: historia przejazdów i miejsce parkowania wczytywane z pominięciem błędnych wpisów (jak ulubione,
  dom, praca i ostatnie cele od wersji 396) – dotąd jeden zły wpis (np. z kopii ustawień) psuł okno historii, zapis przejazdu po
  dojechaniu do celu i „gdzie jest moje auto”. (Pierwsza wersja poprawki odrzucała też ulubione bez nazwy – zamiast nazywać je „Miejsce”
  jak od wersji 396; wyłapał to `t_v396` w regresji – poprawione przed publikacją.)
- 538 `jz/patch538.py`, `pwt/t_v538.py`: „Zaparkowane auto” w wyszukiwarce z dniem, gdy nie dziś („wczoraj 20:40”, „21.12 07:15”)
- 539 `jz/patch539.py`, `pwt/t_v539.py`: „Co nowego” (536, 538)
Regresja na 539 (wszystkie testy t_v231–t_v539 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2713/2714 – jedyny błąd
`t_v396` wyłapał zbyt ostre odrzucanie ulubionych w pierwszej wersji 537 (poprawione); po poprawce `t_v396` 7/7, a testy ulubionych
(`t_v427`, `t_v436`, `t_v536`–`t_v538`) powtórzone na ostatecznej 539 – bez błędów. Każdy nowy test przechodzi na swojej wersji i nie
przechodzi na poprzedniej. axe (x281, x433, x470, x476; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon).
Nowe narzędzie `pwt/vcmp.js`: porównanie pierwszej pasującej gałęzi poleceń głosowych w dwóch wersjach dla listy fraz (np. ze wszystkich
testów) – przy zmianach w poleceniach widać od razu, które dotychczasowe frazy zmieniły znaczenie.

## Wersje 540–542 – „Północ u góry”; tekst w poziomie

- 540 `jz/patch540.py`, `pwt/t_v540.py`: `html{-webkit-text-size-adjust:100%;text-size-adjust:100%}` – iPhone (Safari) nie powiększa sam
  tekstu po obróceniu do poziomu (przyciski i paski mają stałe rozmiary); w Chromium bez zmian; ręczne powiększanie strony działa
- 541 `jz/patch541.py`, `pwt/t_v541.py`: „Północ u góry” – mapa się nie obraca (obrót 0°), widok płaski, auto na środku ekranu, auto
  z góry w kierunku jazdy; włączanie: kompas w widoku jazdy (gdy mapa nie jest obrócona ręcznie – dotąd nic nie robił), ustawienia
  „Wygląd i mapa”, głos („północ u góry”, „kierunek jazdy u góry”, „nie obracaj mapy”); przycisk 3D wraca do zwykłego widoku; zapamiętane.
  Domyślnie wyłączone; wszystkie miejsca, które ustawiały obrót „-kierunek jazdy”, biorą go teraz z jednej funkcji (hdR)
- 542 `jz/patch542.py`, `pwt/t_v542.py`: „Co nowego” (541)

## Wersje 543–548 – „Co nowego” w całości; głos: przystanki, zgłoszenia z potwierdzeniem, miejscowość, radar opadów

- 543 `jz/patch543.py`, `pwt/t_v543.py`: „Co nowego” – gdy nowości jest więcej niż 7, wiersz „…i więcej drobniejszych poprawek” to
  przycisk (dotknięcie albo Enter) – pokazuje pozostałe wpisy w tym samym oknie (dotąd zostawały ukryte)
- 544 `jz/patch544.py`, `pwt/t_v544.py`: „ile do przystanku?”, „kiedy dojedziemy do przystanku?”, „kiedy przystanek?” – droga i czas do
  najbliższego przystanku na trasie (od wersji 533 szukało miejsca o nazwie „przystanku”, a „kiedy dojedziemy do przystanku” podawało
  czas dojazdu do celu); bez przystanków – podpowiedź
- 545 `jz/patch545.py`, `pwt/t_v545.py`: samo „policja”, „kontrola drogowa”, „wypadek”, „roboty drogowe”, „dziura w drodze”, „zwierzę na
  drodze”, „mgła”, „ślisko” – pytanie „Zgłosić …?” z przyciskami (głosem „tak” / „nie”), przy wypadku także „Pomoc – 112”; zgłoszenie
  dopiero po potwierdzeniu; samo „112” – jak „wezwij pomoc”
- 546 `jz/patch546.py`, `pwt/t_v546.py`: „co to za miejscowość?” – jak „gdzie jestem”; „radar opadów” / „wyłącz radar opadów”;
  „ruch na drodze” – korki; „pokaż parkingi” – parkingi
- 547 `jz/patch547.py`, `pwt/t_v547.py`: pomoc głosowa – „Co to za miejscowość?”, „Ile do przystanku?”, „Radar opadów”
- 548 `jz/patch548.py`, `pwt/t_v548.py`: „Co nowego” (543–546)
Regresja na 548 (t_v231–t_v548 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2780/2781 – jedyny błąd `t_v478` to sam
test: po północy „godzina sprzed dwóch godzin” wypadała wczoraj (np. 22:33 o 00:33), a taka godzina dziś jest jeszcze przed nami –
aplikacja słusznie nie mówiła „jutro”; test bierze teraz godzinę sprzed 10 minut (00:00–00:10 – pomija sprawdzenie), po poprawce 9/9.
axe (x281, x433, x470, x476; dzień i noc): pierwsze przejście wyłapało w 543 etykietę czytnika ekranu niezgodną z widocznym napisem
„…i więcej drobniejszych poprawek” (label-content-name-mismatch) – etykieta usunięta (nazwa = widoczny napis), po poprawce bez naruszeń;
`t_v543` i `t_v548` powtórzone na ostatecznej 548. Soak (x266) – 0 błędów (1 oczekiwany errNote Photon). Przykłady pomocy głosowej
(x394vhelp, 243 polecenia w 3 sytuacjach) – bez nowych problemów (jedyny – „Kraków” bez wyszukiwarki w testach, jak dotąd).

## Wersje 549–551 – głos: komisariat policji, godziny słowami

- 549 `jz/patch549.py`, `pwt/t_v549.py`: najbliższy komisariat policji – „gdzie jest policja?”, „komisariat policji”, „jedź na policję”
  (jak szpital i apteka: okienko z „Prowadź” albo od razu trasa; zapytanie amenity=police w promieniu 20 km); samo „policja” – nadal
  pytanie o zgłoszenie (545); pomoc głosowa – „Gdzie jest policja?” w grupie „W nagłej sytuacji”
- 550 `jz/patch550.py`, `pwt/t_v550.py`: godziny słowami w poleceniach o czasie – „chcę być na ósmą”, „ósmą trzydzieści”, „wyjazd o wpół
  do ósmej”, „siódmej czterdzieści pięć”, „dwudziestą pierwszą piętnaście”, „na ósmą wieczorem” (20:00) – zamieniane na cyfry przed
  rozpoznaniem polecenia; tylko w zdaniach o czasie i gdy po godzinie nic więcej nie ma („dojedziemy do drugiej bramy” – bez zmian);
  test porównuje odpowiedzi i pola z wersją cyframi
- 551 `jz/patch551.py`, `pwt/t_v551.py`: „Co nowego” (549, 550)
Regresja na 551 (t_v231–t_v551 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2803/2804 – jedyny błąd `t_v354` to sam
test: porównywał „Która godzina?” z „która godzina” w dwóch kolejnych chwilach, które wypadły po obu stronach pełnej minuty
(„Jest 04:01.” / „Jest 04:02.”); test przyjmuje teraz obie odpowiedzi o godzinie, po poprawce 12/12.
axe (x281, x433, x470, x476; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon).

## Wersje 552–554 – odcinki płatne na trasie; awaria przejazdu głosem

- 552 `jz/patch552.py`, `pwt/t_v552.py`: z odpowiedzi OSRM (klasa „toll” na skrzyżowaniach kroku) długość płatnych odcinków trasy –
  w planerze „· odcinki płatne: ok. N km”, na liście tras znaczek „Opłaty” (kontrast ≥ 4,5), głosem „czy trasa jest płatna?”, „czy są
  opłaty?”, „czy trzeba płacić?” (w planerze i w jeździe); trasa bez płatnych odcinków – bez dopisku; bez danych (np. trasa z TomTom) –
  „Nie mam danych o opłatach na tej trasie.” Test podaje własną odpowiedź serwera tras z oznaczonymi krokami; pomoc głosowa –
  „Czy trasa jest płatna?” w grupie „Unikanie dróg”
- 553 `jz/patch553.py`, `pwt/t_v553.py`: „zapory nie działają”, „rogatki się nie zamykają”, „światła na przejeździe nie działają”,
  „awaria przejazdu”, „przejazd nie działa” – pytanie „Zgłosić awarię najbliższego przejazdu?” (przejazd do 400 m; bez przejazdu – „…
  przejazdu w tym miejscu?”), zgłoszenie dopiero po potwierdzeniu, w okienku przypomnienie o 112 i numerze z tabliczki; samo „światła
  nie działają” (np. na skrzyżowaniu) – bez pytania o przejazd
- 554 `jz/patch554.py`, `pwt/t_v554.py`: „Co nowego” (552, 553)
Regresja na 554 (t_v231–t_v554 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2828/2828. axe (x281, x433, x470, x476; dzień
i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon). Przegląd zrzutów (x_review554: planer ze znaczkiem „Opłaty”,
„Wygląd i mapa”, „Co nowego” rozwinięte; 390 px dzień i noc, 320 px) – bez uwag.

## Wersje 555–562 – biblioteki wbudowane, bez internetu, brak zgody na GPS, legenda mapy

- 555 `jz/patch555.py` (+ `jz/lib/`: Leaflet 1.9.4 – BSD-2-Clause, fflate 0.8.2 – MIT, z licencjami; sha256: leaflet.min.js db49d0…,
  leaflet.css a78371…, fflate umd c3b34f…), `pwt/t_v555.py`: Leaflet (JS i arkusz) i fflate wbudowane w stronę – dotąd przy niedostępnym
  cdnjs (sieć z blokadą, pierwsze uruchomienie przy słabym zasięgu) aplikacja w ogóle nie startowała („L is not defined”), a przy
  niedostępnym jsdelivr nie dało się rozpakować rozkładu; bez „preconnect” do cdnjs. Service worker (`sw.js`): lista CDN pusta, przy
  aktywacji usuwa dawne kopie bibliotek z pamięci telefonu. Test: przy zablokowanych cdnjs i jsdelivr wszystko działa, zero zapytań do
  CDN; przejście ze starego service workera (biblioteki w pamięci) na nowy – kopie usunięte, aplikacja działa
- 556 `jz/patch556.py`, `pwt/t_v556.py`: bez internetu (navigator.onLine = false) – „brak internetu” na początku żółtego napisu (jako
  ostrzeżenie, bez „problem z wczytaniem mapy”), wyjaśnienie po dotknięciu; netErr: „brak internetu w telefonie – spróbuj ponownie, gdy
  wróci zasięg”; ekran ładowania znika od razu bez internetu albo gdy mapa się nie wczytała (dotąd zawsze 7 s)
- 557 `jz/patch557.py`, `pwt/t_v557.py`: brak zgody na lokalizację – w polu startu „Start: wpisz adres (brak GPS)”, w planerze komunikat
  z „Jak włączyć lokalizację?” (okno z instrukcją), błąd przy „Jedź” bez startu: „brak zgody…”, po udzieleniu zgody (zdarzenie zmiany
  uprawnienia) GPS rusza sam; powtórny błąd GPS nie wstawia komunikatu od nowa (czytnik ekranu nie powtarza)
- 558 `jz/patch558.py`, `pwt/t_v558.py`: Ustawienia → „Znaki na mapie” – legenda: przejazdy (zwykły, bez zapór i świateł, kropki z daleka),
  pociągi (wybrany wygląd), fotoradary, znaki i sygnalizacja, zgłoszenia kierowców, miejsca przy trasie, szpilki, kolory korków; ikony
  rysują funkcje mapy (drawXMark, drawXDot, drawTrainSkin, pin, startMark dostały opcjonalne płótno), noc – tło jak mapa nocą; szukanie
  „legenda”, „ikony”, „oznaczenia”
- 559 `jz/patch559.py`, `pwt/t_v559.py`: planer – rzędy przewijane w bok (skróty celów, wygląd auta) wygaszają się przy brzegu, za którym
  jest więcej (klasy hsL / hsR, także po zmianie rozmiaru i zawartości)
- 560 `jz/patch560.py`, `pwt/t_v560.py`: Osiągnięcia – „Wyzwania dnia” wyśrodkowane jak reszta kart (poziomo, tablet; margines w stylu
  elementu wygrywał z arkuszem)
- 561 `jz/patch561.py`, `pwt/t_v561.py`: przy ręcznym pobieraniu (mapa okolicy, trasa offline) – prośba o pamięć trwałą
  (navigator.storage.persist), tylko gdy jej nie ma
- 562 `jz/patch562.py`, `pwt/t_v562.py`: „Co nowego” (555–561)
Narzędzia: `pwt/sw554.js` (stary service worker do testu przejścia), `pwt/x_states.py` (zrzuty stanów brzegowych: pierwsze uruchomienie,
brak zgody na GPS, bez internetu, poziomo), `pwt/x459sweep.py` (+ dział „Znaki na mapie”). Lint: fflate jako znana zmienna globalna,
biblioteki wbudowane pomijane w porównaniu.
Regresja na 562 (t_v231–t_v562 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2907/2907. axe (x281, x433, x470, x476 oraz nowy
x562: legenda, planer bez zgody na lokalizację, „brak internetu”, „Co nowego”; dzień i noc) – bez naruszeń (x562 znalazł brak dostępu
z klawiatury do przewijanej legendy – poprawione w 558 przed publikacją: obszar legendy z tabindex i rolą region, nagłówki grup jako
nagłówki; po poprawce ponownie t_v555–t_v562 oraz 31 testów ustawień: 357/357). soak (x266) – 0 błędów (1 oczekiwany errNote Photon).

## Wersje 563–567 – pewniejsze pobieranie rozkładu, odchudzony rozkład (pt_app.zip), odporność na zawieszone połączenia

- 563 `jz/patch563.py`, `pwt/t_v563.py`: pobieranie rozkładu z kontrolą postępu – 30 s bez nowych danych przerywa pobieranie (zerwane
  połączenie wcześniej potrafiło wisieć do końca sesji: ttBusy zostawało ustawione, rozkład się nie wczytywał, żadnych ostrzeżeń
  o pociągach), potem zwykły harmonogram ponowień; w trakcie „Rozkład jazdy: pobieranie… N%”. Test: serwer, który nie odpowiada wcale
  (prawdziwe 30 s), połączenie zerwane w połowie (strumień w teście), zwykłe pobieranie w kawałkach z postępem i wczytaniem rozkładu
- 564 `jz/patch564.py`, `pwt/t_v564.py`: otwarcie IndexedDB z limitem 6 s – przy zawieszonej bazie (błędy przeglądarek, uszkodzona
  pamięć strony) przez minutę tylko sieć; dotąd kafelki mapy (tileBuf czeka na idbGet) i rozkład wisiały bez końca – pusta mapa
- 565 `jz/patch565.py`, `pwt/t_v565.py`: podgląd dojazdu znajomego (#sledz=…) – zapytanie z limitem 8 s i bez nakładania się; przy
  zawieszonym serwerze po ok. 30 s „Brak połączenia – Próbuję ponownie…”
- 566 `jz/patch566.py`, `pwt/t_v566.py`, `tools/gtfs_slim.py` (w gałęzi main, uruchamiany w `.github/workflows/gtfs.yml`): odchudzony
  rozkład pt_app.zip obok pełnego polish_trains.zip – tylko pociągi (filtr jak w aplikacji), kursy z okna dat [dziś − 2, dziś + 21],
  tylko pliki i kolumny czytane przez buildGtfs, tory w shapes_d.txt (przyrostowo w 0,000001°, bez strat – źródło ma najwyżej 6 miejsc
  po przecinku; skrypt odrzuca dokładniejsze współrzędne i wtedy publikowany jest tylko pełny plik). 28,9 MB → ok. 7,6 MB do pobrania,
  ok. 102 MB → ok. 32 MB tekstu do przetworzenia. Aplikacja pobiera najpierw pt_app.zip, przy 404 albo niepełnym archiwum – pełny plik.
  Test (syntetyczny): te same kursy, godziny, przystanki i tory z obu plików, kolejność pobierania i powroty do pełnego pliku. Na
  prawdziwym rozkładzie z 25.12.2026 `pwt/x566real.py` (Wrocław, Warszawa, Kraków przed północą, Gdańsk 6.01, Poznań 14.01): kursy i tory
  identyczne (porównanie JSON), rozpakowanie 7,0 s → 0,7 s, przetworzenie 1,1–1,4 s → 0,5–0,7 s (komputer testowy)
- 567 `jz/patch567.py`, `pwt/t_v567.py`: „Co nowego” (563–566)
Narzędzia: `pwt/probe_hang.py` (serwer przyjmuje połączenie i nigdy nie odpowiada – co wisi: kafelki, Overpass, OSRM, TomTom, GitHub;
jedyne nieograniczone oczekiwanie było przy rozkładzie – 563), `pwt/x566real.py`.
Środowisko testów odtworzone od zera (nowa maszyna): kafelki z gałęzi test-data, osm.pkl z gałęzi testdata (`pwt/osmload.py`, pyosmium),
wersje aplikacji z historii gałęzi main, Leaflet/fflate/axe-core/ESLint 8 z npm, `syncheck.js` (składnia bloków <script>) – `pwt/syncheck.js`.
Regresja na 567 (t_v231–t_v567 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213) w odtworzonym środowisku: 2942/2942
(t_v529 i t_v271 powtórzone po doinstalowaniu biblioteki astral oraz odtworzeniu /tmp/app/m/manifest271.webmanifest i /tmp/ic271 –
kopie manifestu i ikon z gałęzi main). axe (x281, x433, x470, x476, x562; dzień i noc; axe-core 4 z npm) – bez naruszeń; soak (x266) –
0 błędów (1 oczekiwany errNote Photon).

## Wersje 568–569 – ekran włączony w czasie jazdy

- 568 `jz/patch568.py`, `pwt/t_v568.py`: blokada wygaszania ekranu (Screen Wake Lock) – wakeOn(): prośba przy starcie GPS i po powrocie
  do aplikacji, a gdy system zwolni blokadę przy widocznej stronie w czasie jazdy – ponowienie po 1 s; przeglądarka bez blokady (iOS 15 –
  16.3, starsze przeglądarki) – przy starcie jazdy (nie przy samoczynnym starcie GPS) wskazówka, jak ustawić wygaszanie ekranu: pierwszy
  raz okno (LS wlInfo), potem komunikat raz na uruchomienie; iPhone – „Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy”,
  Android – „Wyświetlacz → Wygaszanie ekranu”. Odmowa blokady (rzadka; Chromium bez ekranu w testach zawsze odmawia – „Wake Lock
  permission request denied”, także po Browser.grantPermissions) – jak dotąd bez okna, tylko wpis „ekran” w dzienniku jazdy (BB). Test:
  udawane navigator.wakeLock (przyznanie, zwolnienie, ponowienie), brak API (Android i iPhone), odmowa
- 569 `jz/patch569.py`, `pwt/t_v569.py`: „Co nowego” (568)
Przegląd 360 × 640 (x459sweep, dzień i noc, 33 ekrany, także „Znaki na mapie”) i przykładowy alarm (360 × 640, 390 × 844) – bez uwag.
Regresja na 569 (t_v231–t_v569 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2960/2960. axe (x281, x433, x470, x476,
x562; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon).

## Wersje 570–571 – GPS nie czeka na blokadę wygaszania

- 570 `jz/patch570.py`, `pwt/t_v570.py`: startGps wywołuje wakeOn bez czekania na odpowiedź – dotąd (także przed 568: `await
  navigator.wakeLock.request`) prośba, która nie dostała odpowiedzi, blokowała uruchomienie śledzenia pozycji (watchPosition) – bez
  pozycji i ostrzeżeń; HUD korzysta z wakeOn (ta sama blokada, ponawiana po zwolnieniu). Test: prośba bez odpowiedzi – GPS rusza
  przy starcie aplikacji i przy starcie jazdy; HUD przy trwającej blokadzie bez nowej prośby, po zwolnieniu – ponowienie
- 571 `jz/patch571.py`, `pwt/t_v571.py`: „Co nowego” (570)
Przegląd (`/tmp/probe_misc.py` – bez zmian w aplikacji): szukanie w ustawieniach i wyszukiwarka ze znakami specjalnymi i emoji, bardzo
długie nazwy ulubionych i ostatnich celów (360 px – skrócone wielokropkiem, rząd skrótów wygaszony), 4× szybko „Jedź” i „Zakończ” – bez
błędów. Profil procesora 30 s jazdy (CDP): najwięcej czasu zajmuje rysowanie płótna przez przeglądarkę, żadna funkcja aplikacji
powyżej 1,5% – bez zmian.
Regresja na 571 (t_v231–t_v571 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2972/2972. axe (x281, x433, x470, x476,
x562; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon). Narzędzia: `pwt/probe_misc.py`, `pwt/prof.py`
(profil procesora z CDP podczas jazdy).

## Wersje 572–573 – postęp wczytywania rozkładu w napisie u góry

- 572 `jz/patch572.py`, `pwt/t_v572.py`: w trakcie wczytywania rozkładu (ttBusy, bez rozkładu w pamięci) żółty napis „wczytuję rozkład
  jazdy (N%) – ostrzeżenia o pociągach za chwilę” (procent z postępu pobierania – 563) zamiast „brak danych o pociągach – aplikacja nie
  ostrzeże”; po dotknięciu – wyjaśnienie (rozkład się wczytuje, ostrzeżenia o samych przejazdach już działają); nieudane pobranie – jak
  dotąd. Test: wolne pobieranie w kawałkach (postęp rośnie w napisie), wyjaśnienie, po wczytaniu bez napisu, nieudane pobranie
- 573 `jz/patch573.py`, `pwt/t_v573.py`: „Co nowego” (572)
Narzędzie `pwt/chaos.py` – losowe działania użytkownika (panele, ustawienia, planer, jazda, noc, obrót, zbliżanie, zgłoszenia, HUD,
legenda, przykładowy alarm, przejście w tło) z pozycjami GPS: 3 × 150 i 4 × 300 kroków na wersji 571 – bez błędów strony, bez błędów
złapanych przez aplikację, planer i rysowanie działają po wszystkim. Przegląd 1440 × 900 (x459sweep, dzień i noc) – bez uwag.
Regresja na 573 (t_v231–t_v573 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 2982/2983 – jedyny błąd w t_v478 tuż po
północy (00:24): „godzina, która już minęła” (00:13) to przyjazd jutro o 00:13, a wyjazd wypada jeszcze dziś o 23:47 – aplikacja słusznie
mówi „Wyjedź o 23:47…”, test oczekiwał „Wyjedź jutro o …”. Poprawka testu (oba warianty, wyjazd dziś musi być w przyszłości i do 3 h przed
przyjazdem); po poprawce t_v478 9/9. axe (x281, x433, x470, x476, x562; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 574–581 – niepoprawne dane z serwerów, utrata sygnału GPS, przeglądarka bez zapisu

- 574 `jz/patch574.py`, `pwt/t_v574.py`: serwer zwraca niepoprawne dane (np. stronę HTML z kodem 200 zamiast JSON/zip) – wyszukiwarka
  i planer: „serwer zwrócił niepoprawne dane – spróbuj za chwilę” zamiast surowego „Unexpected token '<' … is not valid JSON” (netErr
  rozpoznaje błędy JSON z Chrome, Safari i Firefoksa); rozkład jazdy: „niedostępny – serwer rozkładu zwrócił uszkodzony plik…” zamiast
  „niedostępny (invalid zip data)” i ponowne próby jak przy braku sieci (dotąd uszkodzony plik nie był pobierany ponownie sam); przy
  odświeżaniu zostaje poprzedni rozkład. Zwykłe błędy sieci i kody HTTP – bez zmian
- 575 `jz/patch575.py`, `pwt/t_v575.py`: utrata sygnału GPS w czasie jazdy po trasie – po 15 s bez odczytu żółty napis u góry „brak
  sygnału GPS – pozycja szacowana” (w czasie szacowania pozycji, wersja 105), potem „brak sygnału GPS od 40 s / 2 min”; po dotknięciu –
  wyjaśnienie. Tylko gdy auto jechało (≥ 3 m/s – na postoju telefon może nie podawać odczytów), przy widocznej aplikacji (15 s na odczyt
  po powrocie), nie w podglądzie trasy; w testach tylko z `window.__gpsLostTest` (testy podają pozycję ręcznie, z przerwami)
- 576 `jz/patch576.py`, `pwt/t_v576.py`: przeglądarka nie pozwala zapisywać danych (dostęp do localStorage rzuca wyjątek – np. Safari
  z zablokowanymi plikami cookie) – w oknie „Zanim ruszysz” (pojawia się wtedy przy każdym uruchomieniu) żółte wyjaśnienie, dlaczego
  ustawienia znikną, i co zmienić; test na zablokowanym localStorage (dzień, noc) i na zwykłym (bez wyjaśnienia)
- 577 `jz/patch577.py`, `pwt/t_v577.py`: napis u góry bez powtórzenia – „brak danych o ruchu” bez „· brak danych o korkach” (jedna
  przyczyna: serwer ruchu nie odpowiada); sam napis o korkach – własne wyjaśnienie po dotknięciu; tryb właściciela bez zmian
- 578 `jz/patch578.py`, `pwt/t_v578.py`: „Co nowego” (574–577)
- 579 `jz/patch579.py`, `pwt/t_v579.py`: po powrocie do aplikacji – gdy przez 10 s nie przyjdzie odczyt GPS, śledzenie pozycji startuje
  od nowa (clearWatch + watchPosition z tą samą obsługą błędów – `gpsErrCb` – i tymi samymi ustawieniami); wpis w dzienniku jazdy.
  Test: podmienione document.hidden – bez odczytu po 10 s nowe śledzenie (i odczyt z niego), z odczytem w ciągu 10 s / ponownym
  zniknięciem w tle / bez flagi `__gpsRewatchTest` – bez zmian
- 580 `jz/patch580.py`, `pwt/t_v580.py`: przy utracie sygnału GPS (575) auto szare i lekko przezroczyste (klasa `gpslost`; wartości
  dobrane na zrzutach – przy mocniejszej przezroczystości niebieska linia trasy prześwitywała i auto nadal wyglądało na niebieskie)
- 581 `jz/patch581.py`, `pwt/t_v581.py`: „Co nowego” (579–580)
Przegląd stanów brzegowych (bez zmian w aplikacji poza powyższymi): `pwt/probe_nols.py` – localStorage rzucający wyjątek, IndexedDB
rzucające wyjątek, przepełniona pamięć – aplikacja startuje bez błędów; `pwt/probe_captive.py` – wszystkie serwery zwracają stronę HTML
(200), 503 albo pusty JSON – stąd 574; `pwt/probe_slowcpu.py`, `pwt/probe_tl.py` – start przy spowolnionym procesorze (×4) i oś czasu
zapytań: kilkusekundowy start w testach to czas zamiennika Overpass w Pythonie, nie aplikacji. `pwt/x459sweep.py`: zmienne DPR i ONLYDAY
(zrzuty w wysokiej rozdzielczości, tylko dzień); przegląd 390 × 844 (DPR 2) i 844 × 390 – bez uwag.
Regresja na 581 (t_v231–t_v581 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3057/3057.

## Wersje 582–586 – sygnał GPS: HUD, prędkościomierz, słaby sygnał, ponowne uruchomienie; TomTom

- 582 `jz/patch582.py`, `pwt/t_v582.py`: TomTom zwraca stronę HTML zamiast JSON – w planie trasy „bez danych o ruchu (serwer TomTom
  zwrócił niepoprawne dane)” zamiast surowego błędu przeglądarki (ttErrTxt rozpoznaje błędy JSON); pozostałe opisy bez zmian
- 583 `jz/patch583.py`, `pwt/t_v583.py`: przy utracie sygnału GPS (575) prędkościomierz przygaszony (prędkość szacowana), w trybie HUD
  „brak sygnału GPS · …” nad czasem przyjazdu i przygaszona prędkość (napisu u góry w HUD nie widać)
- 584 `jz/patch584.py`, `pwt/t_v584.py`: słaby sygnał – telefon podaje odczyty, ale niedokładne (> 60 m, odrzucane w onPos):
  „słaby sygnał GPS – pozycja szacowana”, potem „słaby sygnał GPS (±250 m)”, osobne wyjaśnienie, w HUD i w komunikacie na początku
  szacowania („📡 Słaby sygnał GPS”). Liczą się tylko odczyty niedokładne (gpsRaw przy acc > 60) – odczyt dokładny odrzucony jako „skok”
  nie zmienia napisu (inaczej „słaby sygnał GPS (±5 m)”)
- 585 `jz/patch585.py`, `pwt/t_v585.py`: napis o GPS – „Spróbuj ponownie” w wyjaśnieniu uruchamia też śledzenie pozycji od nowa
  (gpsRewatch z 579), zdanie o tym w wyjaśnieniu; przy innych napisach – bez zmian
- 586 `jz/patch586.py`, `pwt/t_v586.py`: „Co nowego” (582–585)
Poprawki testów: t_v580 i t_v583 – przy symulowanej utracie sygnału także `gpsRaw=null` (bez świeżego odczytu z telefonu – stan jak
przy prawdziwej utracie); t_v576, t_v580, t_v583 – zrzuty z numerem wersji w nazwie (uruchomienie na poprzedniej wersji nadpisywało
zrzuty z nowej). Przegląd: tryb HUD i alarm – HUD (z-index 6000) przykrywa pełnoekranowy alarm, ale przy prawdziwym zagrożeniu pasek
dostaje stan „bad” i HUD pokazuje „Nadjeżdża pociąg” na czerwono z miganiem świateł (`pwt/probe_hudalarm.py`; przykładowy alarm z
ustawień nie zmienia paska – HUD jest wtedy zamknięty) – bez zmian; chaos (ziarno 11, 150 kroków) na 585 – bez błędów.
Regresja na 586 (t_v231–t_v586 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3091/3091. axe (x281, x433, x470, x476, x562;
dzień i noc) – bez naruszeń; soak (x266) – 0 błędów (1 oczekiwany errNote Photon). Ta sama kontrola dla 581: axe bez naruszeń, soak 0 błędów.

## Wersje 587–589 – „Sprawdź telefon przed jazdą”

- 587 `jz/patch587.py`, `pwt/t_v587.py`: Ustawienia → Jazda i bateria → „Sprawdź telefon przed jazdą” (arkusz jak historia): lokalizacja
  (brak przeglądarki z GPS, brak zgody + „Jak włączyć?”, brak odczytu > 15 s + „Uruchom GPS od nowa”, niedokładnie > 30 m, działa ±N m,
  nieuruchomiona + „Uruchom GPS”, szukanie), ekran (Screen Wake Lock albo wskazówka iPhone/Android), rozkład jazdy (wczytany / starszy /
  wczytuje się N% / niedostępny + „Spróbuj ponownie”), opóźnienia (świeże / stare + „Spróbuj ponownie” / wczytują się), internet,
  przejazdy w promieniu 5 km (xAll po xReady), zapisywanie ustawień (lsBlocked z 576), alarm i komunikaty („Włącz alarm”), bateria
  (Battery Status, gdy jest), ekran główny (standalone albo „Jak dodać?”). Ikona stanu ✓ / ! / i w kolorze, podsumowanie „Wszystko gotowe
  do jazdy.” albo „Do sprawdzenia: N z M.”; odświeżanie co 2 s tylko przy zmianie treści (przycisk pod palcem nie znika), stop po
  zamknięciu albo gdy w arkuszu jest coś innego; „Zamknij” na całą szerokość, przyklejony na dole. Opis działu „Jazda i bateria”:
  „Sprawdzenie telefonu, tryb HUD, oszczędzanie baterii”. Test: wszystkie stany i przyciski (stuby: permissions, onLine, wakeLock,
  lsBlocked, batSt, gtfs/liveN/liveTs, alarmOn, standalone), noc, zamknięcie, inny arkusz
- 588 `jz/patch588.py`, `pwt/t_v588.py`: wyjaśnienie żółtego napisu („Co oznacza to ostrzeżenie?”) – przycisk „Sprawdź telefon przed
  jazdą” między wyjaśnieniem a szczegółami (węzły: tekst, przycisk, „Szczegóły:…” – textContent zaczyna się jak dotąd); dotknięcie
  zamyka okno i otwiera listę. Przy podmienionym dlg (testy) – bez zmian w oknie
- 589 `jz/patch589.py`, `pwt/t_v589.py`: „Co nowego” (587–588)
`pwt/x589axe.py` – axe dla listy, wyjaśnienia z przyciskiem, napisu „brak sygnału GPS” i HUD bez sygnału (dzień i noc).
Poprawka testu: t_v305 sprawdzał dokładny tekst „…i rogatki.\n\nSzczegóły:” – od 588 między wyjaśnieniem a szczegółami jest przycisk
(wyrażenie regularne dopuszcza oba warianty; na 587 i 589 – 10/10).
Regresja na 589: 3136/3137 – jedyny błąd to t_v305 (format tekstu, jw.); po poprawce 10/10. axe (x281, x433, x470, x476, x562, x589;
dzień i noc) – bez naruszeń poza jednym z wersji 583: w HUD bez sygnału GPS napis „km/h” przygaszony do 40% ma kontrast 3,65:1 (do
poprawy w 592); soak (x266) – 0 błędów.

## Wersje 590–593 – iPhone (iOS < 18.4) z ekranu głównego: ekran gasł; dostępność listy i HUD

- 590 `jz/patch590.py`, `pwt/t_v590.py`: Screen Wake Lock w aplikacjach z ekranu głównego na iOS przed 18.4 jest „przyznawany”, ale nie
  działa (WebKit 254545; Safari 18.4: „Fixed Wake Lock API for Home Screen Web Apps”). `wlBroken()`: iPhone/iPad (isIOS), tryb
  standalone (display-mode albo navigator.standalone), wersja z „OS x_y” w UA < 18.4. Przy starcie jazdy (wakeOn(true)) – wskazówka jak
  w przeglądarkach bez blokady (pierwszy raz okno, potem komunikat) z wyjaśnieniem i radą (aktualizacja albo Blokada automatyczna →
  Nigdy); prośba o blokadę idzie dalej. „Sprawdź telefon przed jazdą” – „Ekran” jako ostrzeżenie. Test: UA iOS 17.5 z ekranu głównego;
  bez zmian dla karty Safari (iOS 17.5), iOS 18.4 z ekranu głównego i Androida
- 591 `jz/patch591.py`, `pwt/t_v591.py`: lista – ikona stanu z rolą `img` i opisem (w porządku / do sprawdzenia / problem / informacja);
  axe na liście (dzień, noc) bez naruszeń
- 592 `jz/patch592.py`, `pwt/t_v592.py`: HUD bez sygnału GPS (583) – „km/h” przygaszone do 50% (kontrast 5,3:1; dotąd 40% – 3,65:1,
  axe: color-contrast), prędkość jak dotąd 40% (duże cyfry); axe na HUD bez naruszeń
- 593 `jz/patch593.py`, `pwt/t_v593.py`: „Co nowego” (590–592)
Poprawka testu: t_v590 liczył wszystkie komunikaty (note) i okna (dlg) w czasie testu – w regresji przyszedł niezwiązany komunikat aplikacji
(zdjęcia lotnicze); teraz liczy tylko te o ekranie (tytuł „Ekran może się wygasić…”). Na 590 i 593 – 13/13, na 589 – 5/13.
Regresja na 593: 3164/3166 – jedyne błędy to t_v590 (jw.); po poprawce 13/13. axe (x281, x433, x470, x476, x562, x589; dzień i noc) –
bez naruszeń (kontrast „km/h” w HUD poprawiony w 592); soak (x266) – 0 błędów.

## Wersje 594–597 – iPhone przed iOS 18.4 bez zachęty do ekranu głównego, wersja aplikacji w liście, przybliżona lokalizacja

- 594 `jz/patch594.py`, `pwt/t_v594.py`: `iosOld()` – iPhone/iPad z „OS x_y” < 18.4 (wspólne z 590: `wlBroken()` = iosOld + standalone).
  Dla iosOld: bez propozycji dodania do ekranu głównego przy trzecim uruchomieniu (pwaAskTry kończy próby), instrukcja „Dodaj do
  ekranu głównego” z uwagą (ekran może gasnąć, iOS 18.4, Safari albo Blokada automatyczna → Nigdy), w liście „Ekran główny” – rada,
  by zostać w Safari (bez „Jak dodać?”). Test: UA iOS 17.5 i 18.4 (Safari, runs=7)
- 595 `jz/patch595.py`, `pwt/t_v595.py`: lista – wiersz „Wersja aplikacji”: „Wersja N.” / „Wersja N – aktualna.” (po udanym verCheck –
  nowe `window.verOkAt`; samo verAt ustawia się też przy nieudanym zapytaniu) / „Jest nowsza wersja (M, masz N)…” + „Odśwież”
  (zapis verAsk jak przy pytaniu o odświeżenie). t_v587: kolejność wierszy dopuszcza „wersję” na końcu
- 596 `jz/patch596.py`, `pwt/t_v596.py`: same odczyty ≥ 1 km (np. wyłączona dokładna lokalizacja) przez 30 s – komunikat
  „📍 Tylko przybliżona lokalizacja” (raz na uruchomienie, ±… z fmtKm, rada preciseHow(): iPhone – Witryny Safari → „Dokładna
  lokalizacja”, inne – Lokalizacja → uprawnienia aplikacji → przeglądarka), wpis w dzienniku jazdy; dokładny odczyt zeruje odliczanie.
  Lista: „Lokalizacja (GPS)” – przybliżona pozycja i ta sama rada (gdy najnowszy odczyt jest przybliżony: gpsRaw nowszy od gpsAt albo
  przyjęty odczyt ≥ 1 km)
- 597 `jz/patch597.py`, `pwt/t_v597.py`: „Co nowego” (594–596)
Regresja na 597: 3193/3194 – jedyny błąd w t_v527 (polecenie głosowe „pokaż przejazdy” w jeździe odpowiedziało „Przejazdy na trasie jeszcze
się wczytują.” – wyścig z wczytywaniem przejazdów; test sprawdza małe „przejazd”); ponowne uruchomienie na 597 – 10/10 dwa razy (bez zmian
w kodzie). axe (x281, x433, x470, x476, x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 598–600 – blokada wygaszania ekranu: tryb niskiego zużycia energii, odmowa

- 598 `jz/patch598.py`, `pwt/t_v598.py`: każda rada „Blokada automatyczna → Nigdy” (wskazówka przy starcie jazdy – 568 i 590, lista –
  587 i 590, instrukcja dodania do ekranu głównego – 594) z dopiskiem: w trybie niskiego zużycia energii to ustawienie jest zablokowane
  na 30 s (Apple: „Auto-Lock (defaults to 30 seconds)”), więc na czas jazdy trzeba ten tryb wyłączyć. Test: UA iOS 17.5 z ekranu głównego,
  iPhone bez Wake Lock (Safari), Android – bez dopisku
- 599 `jz/patch599.py`, `pwt/t_v599.py`: odmowa Screen Wake Lock przy widocznej aplikacji (`wlDenied`) – przy starcie jazdy (wakeOn(true))
  komunikat „Ekran może się wygasić w czasie jazdy” z przyczyną (oszczędzanie baterii / tryb niskiego zużycia energii) i radą, raz na
  uruchomienie; lista: „Ekran” – ostrzeżenie do udanej prośby. W testach (headless zawsze odmawia) tylko z `window.__wlDenyTest`
- 600 `jz/patch600.py`, `pwt/t_v600.py`: „Co nowego” (598–599)
Regresja na 600 (t_v231–t_v600 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3218/3218. axe (x281, x433, x470, x476, x562,
x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 601–603 – propozycja listy przy drugim uruchomieniu; „Internet”: sieć jest, dane nie

- 601 `jz/patch601.py`, `pwt/t_v601.py`: `chkAskTry()` (jak pwaAskTry): raz, przy drugim uruchomieniu (licznik `runs`), bez trasy,
  podglądu i otwartych paneli, auto stoi, bez innego komunikatu – „✅ Sprawdź telefon przed jazdą” z „Sprawdź” (chkPhone) / „Nie teraz”;
  próby co 5 s od 45 s (po propozycji ekranu głównego i podpowiedzi), najwyżej 2 min; `chkAsk` poza kopią danych (NOX). W testach tylko
  z `window.__chkAskTest`
- 602 `jz/patch602.py`, `pwt/t_v602.py`: lista – „Internet”: navigator.onLine, ale mapa się nie pobiera (vecErr) i do tego opóźnienia
  (LV.fails ≥ 2), rozkład (ttFails ≥ 2) albo przejazdy (xErr < 3 min) – ostrzeżenie: zasięg i dane komórkowe dla przeglądarki (iPhone:
  Ustawienia → Sieć komórkowa → Safari); sama mapa albo same dane o pociągach – „Jest połączenie.” (awaria jednego serwera, nie sieci)
- 603 `jz/patch603.py`, `pwt/t_v603.py`: „Co nowego” (601–602)
Regresja na 603 (t_v231–t_v603 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3241/3241. axe (x281, x433, x470, x476, x562,
x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 604–608 – lista w zgłoszeniu, „Na miejscu”, dźwięk ostrzeżeń, tryb cichy iPhone’a

- 604 `jz/patch604.py`, `pwt/t_v604.py`: `bbSnapshot()` – pole `check`: wynik `chkItems('')` (punkt, stan, opis do 200 znaków);
  także w zgłoszeniu zapisanym na urządzeniu (`bbrep`)
- 605 `jz/patch605.py`, `pwt/t_v605.py`: bez form rodzajowych przy dojeździe – baner i dolny pasek „Na miejscu” (dotąd „Dojechaliśmy”),
  pod nim nazwa celu do pierwszego przecinka (`arrName`; „Cel”, „Punkt 51.1, 17.0”, same współrzędne, „Wskazany punkt” – bez nazwy, wtedy
  „Jesteśmy u celu”); głos „Jesteśmy na miejscu…”, „Jesteśmy na parkingu. Do celu jest około … metrów pieszo.”, „Jesteśmy przy
  przystanku…”; teksty do własnych nagrań; pomoc głosowa: „Zróbmy przerwę” i „Ile kilometrów dziś?” (zamiast „Jestem zmęczony”,
  „Ile dziś przejechaliśmy?” – polecenia w każdej formie działają jak dotąd). Zmienione stare testy: t_v258, t_v265, t_v275, t_v277,
  t_v278, t_v518, t_v383, t_v531 (nowe teksty)
- 606 `jz/patch606.py`, `pwt/t_v606.py`: lista „Sprawdź telefon” – punkt `snd` „Dźwięk ostrzeżeń” (informacja, po „Alarm o pociągu”):
  iPhone – tryb cichy (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia (dźwięki Web Audio i zwykle mowa; strona nie
  może tego sprawdzić), inne – głośność multimediów; „Posłuchaj przykładu” = `alarmDemo()`; przy wyciszonych komunikatach punktu nie ma.
  t_v587: kolejność punktów bez `snd`
- 607 `jz/patch607.py`, `pwt/t_v607.py`: „Zanim ruszysz” na iPhonie – punkt „Wyłącz tryb cichy.” (`#introSnd`, ukryty poza iOS;
  `#intro li[hidden]{display:none!important}`); 375×667 i 390×844 – punkt da się przewinąć, „Rozumiem” widoczny
- 608 `jz/patch608.py`, `pwt/t_v608.py`: „Co nowego” (604–607)

Od 27.12.2026 `pwt/h.py` podaje bazę przejazdów (`przejazdy/…` z raw.githubusercontent.com) ze stałej kopii `XSDATA`
(domyślnie `/tmp/pwt/xsdata/przejazdy` – pliki z commitu cd76211, baza z 1.12.2026, plus `sct.json` z 27.12.2026), a nie z bieżącego
repozytorium: cotygodniowa aktualizacja bazy nie zmienia wyników testów.
Odtworzenie kopii: w klonie gałęzi main `mkdir -p /tmp/pwt/xsdata/przejazdy && for f in $(git ls-tree --name-only cd76211 przejazdy/);
do git show cd76211:$f > /tmp/pwt/xsdata/$f; done` (oraz `git show 5b5f390:przejazdy/sct.json > /tmp/pwt/xsdata/przejazdy/sct.json`).
Regresja na 608 (t_v231–t_v608 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3293/3293. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 609–614 – strefy czystego transportu (SCT); propozycje po zakończeniu trasy

Dane: `tools/sct_pl.py` w akcji „Baza przejazdów” (gałąź main) – relacje i zamknięte linie `boundary=low_emission_zone` z wyciągu
OSM Polski, obrys z linii (role outer/inner), uproszczony do ok. 2 m, do `przejazdy/sct.json` (tagi: name, website, start_date,
end_date, motor_vehicle:conditional…; prostokąt `bb`; pierścienie `o`/`i` jako [lon, lat, …]). Strefa z niepełnym obrysem jest
pomijana; pusty wynik nie nadpisuje pliku ze strefami. 27.12.2026: Warszawa, Kraków (2 pierścienie), Szczecin, Katowice.
W tej samej akcji zapasowe źródło wyciągu: gdy Geofabrik nie odpowiada – download.openstreetmap.fr i granica `tools/poland.poly`
(granica Polski z aplikacji, na morzu 55,05°N; komórki przecięte granicą są „częściowe”).

- 609 `jz/patch609.py`, `pwt/t_v609.py`: `sctLoad()` (GitHub Pages, potem raw; kopia w IndexedDB `sct`; następna próba za 12 h,
  po błędzie za 1 h), `sctPrep` (strefy zniesione – `end_date` w przeszłości – pomijane; miasto: najbliższe z `SCT_CITY` do 25 km),
  `sctIn` (punkt w obrysie), `sctEdge` (odległość od krawędzi), `sctLine` (próbki co ok. 25 m; wjazd = pierwszy punkt odcinka
  trasy w strefie, który sięga co najmniej 40 m w głąb – ulice graniczne się nie liczą). Planer: wiersz `.rcz` na karcie trasy
  („Strefa czystego transportu: Kraków”, strefa zapowiedziana „(od 1 marca 2099)”), notatka `#sctinfo` z linkami do
  zasad (website z OSM; czyszczona w `clearRoute`); `route.sct` przy trasie prowadzenia; przełącznik `sctOn` (Jazda i bateria). Testy wstrzykują strefę
  testową (`SCT=sctPrep(…)`, `sctNext` daleko w przyszłości)
- 610 `jz/patch610.py`, `pwt/t_v610.py`: `sctAhead(al)` przy każdym odczycie na trasie – do 800 m przed wjazdem komunikat
  „🌿 Strefa czystego transportu za … m” (ikona liścia, zielony), pod spodem miasto i wymaganie, głos (say, kategoria „Road”):
  „Za … metrów strefa czystego transportu.”; raz na strefę na 30 min (`sctSaidAt`); czeka przy alarmie, karcie czekania, oknie,
  pytaniu i czerwonym banerze; strefa zapowiedziana i start w strefie – bez komunikatu
- 611 `jz/patch611.py`, `pwt/t_v611.py`: `drawSct()` w `drawMarkers` (po śladach przejazdów, przed trasą) – przerywana linia
  3 px z obwódką 6 px (zielona; zapowiedziana – szara; noc – jaśniejsze), tylko gdy widok jest w pobliżu strefy; odcinki poza
  ekranem i za kamerą pomijane; w pomiarze szybkości (`PF_L`)
- 612 `jz/patch612.py`, `pwt/t_v612.py`: „Przed nami” – wiersz `k:'z'` („Strefa czystego transportu”, „Kraków – wjadą tylko auta
  spełniające jej wymagania”), „co przed nami” głosem; po wjeździe i dla strefy zapowiedzianej – bez wiersza
- 613 `jz/patch613.py`, `pwt/t_v613.py`: `clearRoute()` chowa widoczny komunikat z przyciskiem „Dodaj przystanek” albo „Wróć do
  przystanku” (bez trasy `pdAddStop` nic nie robi); inne komunikaty z przyciskami (zgłoszenia, cel od znajomego) zostają
- 614 `jz/patch614.py`, `pwt/t_v614.py`: „Co nowego” (609–613)
Regresja na 614 (t_v231–t_v614 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3346/3346. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 615–618 – napis przy granicy strefy, strefa w podglądzie miejsca, przyciski podglądu bez nachodzenia

- 615 `jz/patch615.py`, `pwt/t_v615.py`: `drawSct` – plakietka „Strefa czystego transportu” (zielona z liściem; zapowiedziana – szara
  „… od 1 marca 2099”) w punkcie granicy najbliższym (W/2, 0,45·H), przesunięta do środka przy brzegu ekranu; bez napisu, gdy ten punkt
  jest bliżej niż 60 px od boku, 90 px od góry albo 130 px od dołu; `drawSct.lab` = {x, y, w, t} (do testów)
- 616 `jz/patch616.py`, `pwt/t_v616.py`: `sctPlace(it)` w `enterBrowse` – „🌿 W strefie czystego transportu” (miasto i wymaganie;
  zapowiedziana – „Strefa czystego transportu od …”), 0,7 s po otwarciu podglądu; dane wczytywane, jeśli ich jeszcze nie ma
- 617 `jz/patch617.py`, `pwt/t_v617.py`: przyciski podglądu `#brwGo`, `#brwFav`, `#brwBack` – dotąd przy `left:50%` miały najwyżej
  połowę szerokości ekranu, napis się zawijał i przyciski nachodziły na siebie (9 px na 390 px, 29 px na 320 px, do 61 px przy dużym
  interfejsie). Teraz `width:max-content`, najwyżej między kolumnami przycisków mapy (`100vw − 148px`, przy ui1/ui2 podzielone przez
  powiększenie), na ekranie do 360 px czcionka 0,94rem, a `brwStack()` (0,42 s po otwarciu – po animacji wejścia; po zmianie rozmiaru
  okna; po „Zapisano”) podnosi wyższy przycisk, gdy niższy zawinął napis
- 618 `jz/patch618.py`, `pwt/t_v618.py`: „Co nowego” (615–617)
- t_v457 (od 618): godzina „Będziesz tu ok. …” na tablicy może być o minutę późniejsza niż na liście przejazdów (tablica liczona
  chwilę później – na granicy minuty test raz nie przeszedł). `tools/sct_pl.py` jest tylko w gałęzi main (kopia w tej gałęzi usunięta).
Regresja na 618 (t_v231–t_v618 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3376/3377 – t_v457 (minuta różnicy, opisane
wyżej; potem 10/10 trzy razy). axe (x281, x433, x470, x476, x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 619–621 – przypomnienie o strefie raz dziennie, dotknięcie napisu strefy

- 619 `jz/patch619.py`, `pwt/t_v619.py`: przypomnienie przed wjazdem do strefy – raz dziennie dla strefy (`sctSaidAt` = wpis `sctSaid`
  w pamięci telefonu: strefa → dzień; zostaje tylko dzisiejszy; poza kopią danych – NOX), przełącznik `sctWarn` „Przypominaj przed
  wjazdem do strefy” (Jazda i bateria) – bez niego informacja w planerze, granica na mapie i „Przed nami” zostają
- 620 `jz/patch620.py`, `pwt/t_v620.py`: `sctTap(x,y)` w `mapTap` (po przejazdach, pociągach i trasach alternatywnych): dotknięcie
  plakietki strefy (`drawSct.lab` z `h` i `z`) – „🌿 Strefa czystego transportu – Kraków”, („Obowiązuje od …”), wymaganie,
  „Zasady” (window.open strony z OSM, noopener) i „OK”; bez strony – bez przycisków
- 621 `jz/patch621.py`, `pwt/t_v621.py`: „Co nowego” (619–620)
- `pwt/x618coll.py` (sonda): przyciski nachodzące na siebie w stanach aplikacji (mapa, trasa, przegląd trasy, „Przed nami”, planer,
  podgląd miejsca) na 8 rozmiarach ekranu i przy powiększonym interfejsie; element jest „na wierzchu”, gdy elementFromPoint w jego
  środku zwraca jego samego albo jego potomka. 618: poza przyciskami podglądu (naprawione w 617) tylko nakładanie o 4–6 px przycisków
  w prawej kolumnie w poziomie (układ ściśnięty celowo) i przycisk „Jedź” nad przewijaną treścią planera (po przewinięciu wszystko widać)
Regresja na 621 (t_v231–t_v621 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3398/3398. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 622–629 – strefy czystego transportu z daleka i przy trasach alternatywnych, godziny otwarcia z OpenStreetMap

- 622 `jz/patch622.py`, `pwt/t_v622.py`: `drawSct` rysuje granicę także wtedy, gdy prostokąt strefy jest na ekranie (przegląd całej trasy,
  oddalona mapa), a nie tylko przy środku widoku do ok. 10 km od strefy; napis (plakietka) tylko przy strefie zajmującej na ekranie
  co najmniej 160 px – z daleka sama granica, bez napisu zasłaniającego cel i trasę; `drawSct.n` – liczba rysowanych stref
- 623 `jz/patch623.py`, `pwt/t_v623.py`: planer z trasami alternatywnymi – znaczek „Omija strefę” (liść) przy trasie bez strefy, gdy inna
  proponowana trasa do niej wjeżdża; bez znaczka, gdy wjeżdżają wszystkie, gdy żadna i przy wyłączonych strefach
- 624 `jz/patch624.py`, `pwt/t_v624.py`: `ohParse` / `ohDay` / `ohState` / `ohTxt` – podzbiór składni `opening_hours` (24/7, reguły „;” i
  dodatkowe „,”, dni tygodnia, PH – polskie dni wolne `plHol` z Wielkanocą i Wigilią od 2025, miesiące i daty, godziny przez północ,
  off/open/unknown, komentarz = dni bez pewności); czego parser nie zna – nic nie pokazuje; w święto bez PH – nic. Na wycinku OSM
  Wrocławia parser rozumie 720 z 722 wartości; 72 przypadki w Node i 200 000 losowych napisów bez wyjątku. Lista „W pobliżu”:
  „otwarte do 22:00”, „otwarte całą dobę”, „zamknięte – otwarcie jutro o 06:00” (twarda spacja po „o” i „w”)
- 625 `jz/patch625.py`, `pwt/t_v625.py`: „Po drodze” – stan w chwili dojazdu (`xEtaS`), parking przy celu – w chwili przyjazdu do celu;
  „zamknięte, gdy dojedziemy – …”; godziny z odpowiedzi Overpass (`loadPoi`)
- 626 `jz/patch626.py`, `pwt/t_v626.py`: `ohPick` – najbliższe miejsce nie zamknięte w chwili dojazdu (nieznane godziny – jak czynne;
  wszystkie zamknięte – najbliższe z uwagą); `pdVoice`, `pdGoVoice`, `nb2Voice` (apteka, komisariat; szpital bez zmian), `fuelAdvice`
  („Zatankuj: …” – najdalsza w zasięgu, która będzie czynna); stan w komunikacie na ekranie
- 627 `jz/patch627.py`, `pwt/t_v627.py`: wyniki Photona z kluczem usługi (amenity, shop, tourism, leisure, office, craft, healthcare)
  zachowują numer obiektu OSM (`osm`: N/W/R + numer); `ohFetch` – jedno zapytanie Overpass „node(…);out tags;” (pamięć wyników);
  `ohPlace` – pigułka `#brwOh` nad „Prowadź tutaj” (w `brwStack`), znika po wyjściu z podglądu
- 628 `jz/patch628.py`, `pwt/t_v628.py`: planer – `ohDest` pod trasami: „Cel: otwarte do 20:00 (godziny z OpenStreetMap)” albo
  „Cel: zamknięte, gdy dojedziemy – …” (wybrana trasa i godzina wyjazdu); `osm`/`oh` celu z wyszukiwarki, `pickDest`, „Nowy cel”
  i „Prowadź tutaj”
- 629 `jz/patch629.py`, `pwt/t_v629.py`: „Co nowego” (622–628)
- `pwt/chaos_sct.py`: „małpa” ze sztuczną strefą przy Rynku (przegląd trasy, dotknięcie napisu, przełączniki, podgląd miejsca w strefie,
  jazda w strefę) – 3 × 160 kroków na 622 bez błędów
Regresja na 629 (t_v231–t_v629 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3480/3480. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 630–634 – apteki i ładowarki w „W pobliżu”, godziny otwarcia zapamiętanych miejsc, komunikat o zamknięciu celu

- 630 `jz/patch630.py`, `pwt/t_v630.py`: „W pobliżu” – kategoria „Apteki” (Overpass `nwr(around:3000)[amenity=pharmacy]` w tym samym
  zapytaniu co stacje, ładowarki i parkingi) z godzinami otwarcia i „Prowadź”; napisy przy wczytywaniu i przy braku miejsc z aptekami
- 631 `jz/patch631.py`, `pwt/t_v631.py`: `evInfo` – złącza (`socket:*`: CCS, CHAdeMO, Type 2, Tesla, Type 1, gniazdko 230 V) i największa
  moc (`socket:*:output`, lista „;”, przecinek dziesiętny; kVA pomijane) przy ładowarkach na listach „W pobliżu” i „Po drodze”
- 632 `jz/patch632.py`, `pwt/t_v632.py`: `osmId` (node/way/relation → N/W/R + numer) przy miejscach z Overpass, `osmOk` – numer obiektu
  w ulubionych, ostatnich celach i celu z „Prowadź” na liście (pole pominięte, gdy go nie ma); podgląd i planer pokazują godziny także dla nich
- 633 `jz/patch633.py`, `pwt/t_v633.py`: `ohArrive` (po `barTrip`, co minutę) – cel otwarty teraz, ale zamknięty przy przewidywanym przyjeździe
  (`routeRem`): jeden komunikat na trasę „⏰ Cel może być zamknięty, gdy dojedziemy” z godziną zamknięcia i przyjazdu oraz krótki komunikat
  głosowy; bez komunikatu, gdy cel jest już zamknięty, przy celu (< 300 m) i gdy na ekranie jest coś ważniejszego (wtedy przy następnym odczycie)
- 634 `jz/patch634.py`, `pwt/t_v634.py`: „Co nowego” (630–633)
- `pwt/t_v628.py`: od wersji 636 przyjmuje też „Cel: otwarte do 20:00, przyjazd ok. 20:08 – już po zamknięciu …”
Regresja na 634 (t_v231–t_v634 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3524/3524. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 635–641 – dotknięcie ikonki miejsca na mapie, „już po zamknięciu” w planerze, godziny przy ulubionych i ostatnich celach

- 635 `jz/patch635.py`, `pwt/t_v635.py`: `poiTap` w `mapTap` (po przejazdach, pociągach, trasach alternatywnych i napisie strefy) – ikonki
  stacji, ładowarek, MOP-ów i parkingów przy celu (`drawSignsAll.po` z `placePoi`, obiekt miejsca `o`); komunikat: nazwa, „za 900 m” albo
  „… m od celu”, opłata i liczba miejsc (parking), złącza (ładowarka), godziny w chwili dojazdu; „Dodaj przystanek” / „Prowadź”, „OK”
- 636 `jz/patch636.py`, `pwt/t_v636.py`: `ohDest` – cel otwarty przy wyjeździe, zamknięty przed przyjazdem: „Cel: otwarte do 20:00,
  przyjazd ok. 20:08 – już po zamknięciu (godziny z OpenStreetMap)”; `t_v628` przyjmuje oba brzmienia
- 637 `jz/patch637.py`, `pwt/t_v637.py`: `ohFetchMany` – godziny wielu obiektów jednym zapytaniem (`node(id:…);way(id:…);out tags;`,
  wynik w tej samej pamięci co `ohFetch`); ulubione w wyszukiwarce: stan teraz pod nazwą (nazwa nadal z wielokropkiem)
- 638 `jz/patch638.py`, `pwt/t_v638.py`: `ohArrive` – raz na cel przez 30 min (`ohArrive.k`, `ohArrive.t`), nie raz na trasę: nowa trasa
  do tego samego celu (zjazd z trasy, objazd) bez powtórki; `t_v633` zeruje też `ohArrive.k`
- 639 `jz/patch639.py`, `pwt/t_v639.py`: pigułka godzin w podglądzie miejsca odświeżana co 30 s (`ohPlace.upd`, `ohPlace.tm`; po wyjściu
  z podglądu odświeżanie się kończy)
- 640 `jz/patch640.py`, `pwt/t_v640.py`: ostatnie cele w wyszukiwarce – stan pod nazwą, nad miejscowością (zawija się, godzina nie ginie
  za wielokropkiem; tak samo w ulubionych od 637); `ohWarm` – godziny ulubionych i ostatnich celów jednym zapytaniem
- 641 `jz/patch641.py`, `pwt/t_v641.py`: „Co nowego” (635–640)
- `pwt/t_v632.py`: zastępczy Overpass obsługuje też zapytania o wiele obiektów (`node(id:…)`) – od 637/640 godziny ulubionych i ostatnich
  celów przychodzą jednym zapytaniem po otwarciu wyszukiwarki (w regresji na 641 test bez tej obsługi raz nie przeszedł; po poprawce 11/11 trzy razy)
Regresja na 641 (t_v231–t_v641 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3574/3575 – jedyny błąd to `t_v632`
(opisany wyżej), po poprawce testu 11/11. axe (x281, x433, x470, x476, x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 642–644 – rodzaj miejsca i odległość w podpowiedziach wyszukiwania

- 642 `jz/patch642.py`, `pwt/t_v642.py`: `osmCat` (słownik `OSM_CAT` najczęstszych `osm_key=osm_value` po polsku; drogi – „ulica”, inne sklepy –
  „sklep”; dom/adres – bez rodzaju) – opis wyniku Photona „apteka · Wrocław, 50-001”; nazwa do pola celu (`label`) bez zmian
- 643 `jz/patch643.py`, `pwt/t_v643.py`: `sugDk` – odległość od auta (linia prosta, `rkFmt`: „640 m”, „1,6 km”, „12 km”) w `data-dk` wiersza
  podpowiedzi (wyszukiwarka i planer, także własne miejsca), rysowana przez CSS (`::after` z prawej, miejsce w `padding-right`) – treść
  wiersza (nazwa i opis, textContent), klasa i kolejność bez zmian; bez pozycji GPS – bez odległości
- 644 `jz/patch644.py`, `pwt/t_v644.py`: „Co nowego” (642–643)
- `pwt/t_v456.py`: godzina „możliwego pociągu” na tablicy i na liście porównywana z tolerancją 1 min (prognoza odświeżana co 10 s;
  na granicy minuty raz nie przeszedł w regresji na 644 – 8/9; po poprawce 9/9 trzy razy na 644 i 9/9 na 456)
Regresja na 644 (t_v231–t_v644 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3590/3591 – jedyny błąd to `t_v456`
(opisany wyżej). axe (x281, x433, x470, x476, x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 645–648 – życzenia noworoczne na ekranie startowym, przyciski podglądu miejsca na niskim ekranie

- 645 `jz/patch645.py`, `pwt/t_v645.py`: `seasonNY(d)` – okres 27.12–6.01: na ekranie startowym „Szczęśliwego Nowego Roku! 🥂” i konfetti (🎉, 🎊,
  ✨) wśród płatków zamiast „Wesołych Świąt! 🎄” (emoji fajerwerków 🎆 ma na wielu telefonach kwadratowe ciemne tło – odrzucone po zrzucie);
  test na własnym kontekście z `clock.set_fixed_time` (28.12, 6.01, 20.12, 10.01) i odczytem przy DOMContentLoaded
- 646 `jz/patch646.py`, `pwt/t_v646.py`: `brwStack` – gdy kolumna przycisków podglądu (i pigułka godzin) sięga górnego paska: „Zapisz to
  miejsce” i „Wróć do mojej pozycji” w jednym wierszu (środki na jednej wysokości), „Prowadź tutaj” tuż nad nimi, pigułka nad nim, obok niego
  albo schowana; przy każdym liczeniu położenia z arkusza stylów od nowa (obrót ekranu). Dotąd w poziomie z powiększonym interfejsem
  „Prowadź tutaj” był prawie cały pod paskiem. Pigułka przelicza układ po każdej zmianie napisu. Układ liczony dopiero po animacji wejścia
  przycisków (`getAnimations`, najwyżej 1,2 s czekania) – w pierwszej regresji 646 pomiar w trakcie animacji (obciążony procesor) dał
  pigułkę na „Prowadź tutaj”; test z procesorem 6× wolniejszym (CDP) bez tej poprawki nie przechodzi 3 z 3 razy, z nią – przechodzi.
  `pwt/x645pill.py` – sonda (6 układów ekranu)
- 647 `jz/patch647.py`, `pwt/t_v647.py`: wiersz „Zapisz” / „Wróć” omija znak ograniczenia prędkości (`#lim`) – przesunięcie w prawo, gdy mieści się
  przed prawą kolumną przycisków
- 648 `jz/patch648.py`, `pwt/t_v648.py`: „Co nowego” (645–647)
- `pwt/x618coll.py` na 646: te same nakładania co na 618 (prawa kolumna w poziomie o 4 px, „Jedź” nad przewijaną treścią planera); 13 px
  kompasu w przeglądzie trasy to chwilowe powiększenie kompasu (po 2,5 s – 4 px)
Regresja na 648 (t_v231–t_v648 i t_core, t_hold, t_junc, t_v210, t_plates, t_gest, t_v213): 3618/3618. axe (x281, x433, x470, x476,
x562, x589; dzień i noc) – bez naruszeń; soak (x266) – 0 błędów.

## Wersje 649–651 – godziny otwarcia celu i przystanków na liście „Przed nami”

- 649 `jz/patch649.py`, `pwt/t_v649.py`: `slArrUpd` – przy celu z godzinami (`endPt.oh`/`osm`): zamknięty w chwili przyjazdu (`nowT` + czas jazdy) –
  „przyjazd ok. HH:MM · zamknięte, gdy dojedziemy” (dopisek po `ohFetch`, tylko gdy napis się w międzyczasie nie zmienił)
- 650 `jz/patch650.py`, `pwt/t_v650.py`: przystanek po drodze w „Przed nami” z nazwą („Przystanek: Orlen”, pierwszy człon etykiety) – przystanek
  z `viaList` najbliższy końcowi odcinka (do 300 m), z dopiskiem o zamknięciu jak przy celu; przystanki z planera (`planRoute`) i z `pdAddStop`
  niosą `osm`/`oh`; test z własnym OSRM (dwa odcinki: start → przystanek → cel)
- 651 `jz/patch651.py`, `pwt/t_v651.py`: „Co nowego” (649–650)
- `pwt/x648slow.py` (sonda): nakładanie przycisków przy procesorze 6× wolniejszym (CDP) i czekaniu ×4 – na 648 te same 31 nakładań co przy
  zwykłej prędkości (prawa kolumna w poziomie o 4 px, „Jedź” nad przewijaną treścią planera)

Regresja na 651 (421 plików testów + 7 starszych): 3634/3634; axe (6 sond × dzień/noc): bez naruszeń; przegląd błędów na całej trasie: 0 błędów.

## Wersje 652–659 – godziny otwarcia: cały tydzień, święta, „Ukryj zamknięte”, „Szukaj dalej”, wyjazd na czas; skróty w wyszukiwarce

- 652 `jz/patch652.py`, `pwt/t_v652.py` (+ `pwt/ohdlg.py` – wspólne dla testów okna): pigułka z godzinami w podglądzie miejsca (`#brwOh`)
  to przycisk (`aria-live`, strzałka); dotknięcie (albo Enter) – okno „Godziny otwarcia”: nazwa miejsca i lista 7 dni od dziś (`ohWeek`,
  `ohWeekEl`: dzień ze znaczkami „dziś”/„jutro”/„święto”, święta z datą – „Piątek, 1 stycznia”, godziny przy prawej krawędzi, kilka
  przedziałów – w osobnych wierszach, zamknięte – czerwone, dopiski „w święto może być inaczej” (święto bez reguły PH) i „niepewne”
  (komentarz w OSM), „brak danych”, 24/7 – „Otwarte całą dobę, 7 dni w tygodniu.”); `dlg` przyjmuje `node` (dodatkowa treść w `#dlgX`);
  `ohDay` zwraca też `ru` (niepewność z samych reguł); sprawdzenie w Node: 730 wartości z korpusu Wrocławia × 3 daty – bez wyjątków
- 653 `jz/patch653.py`, `pwt/t_v653.py`: planer – napis „Cel: …” (`#ohinfo`) z rolą przycisku (Tab, Enter, spacja) i strzałką; w oknie
  tygodnia dzień przyjazdu ze znaczkiem „przyjazd ok. HH:MM” (także przy wyjeździe za kilka dni); treść napisu bez zmian
- 654 `jz/patch654.py`, `pwt/t_v654.py`: „W pobliżu” i „Po drodze” – przełącznik „Ukryj zamknięte” w nagłówku (gdy coś z 8 najbliższych
  jest zamknięte – teraz albo w chwili dojazdu); miejsca bez godzin zostają, lista dopełniana dalszymi (`pdList(k,40)`), liczby na
  kategoriach, wybrana kategoria i fokus zostają; wszystkie zamknięte – komunikat; stan do zamknięcia aplikacji
- 655 `jz/patch655.py`, `pwt/t_v655.py`: święto, a w godzinach z OSM nie ma reguły na święta (PH) – dotąd stan „nie wiadomo” (nic); teraz
  szara pigułka „Dziś święto – w inne piątki 08:00–20:00” (`ohHolTxt`: zwykłe godziny tego dnia tygodnia; dotknięcie – tydzień) i w planerze
  „Cel: przyjazd w święto – w inne piątki 08:00–20:00 (godziny z OpenStreetMap)”; z regułą PH, przy komentarzu i w zwykłe dni – bez zmian
- 656 `jz/patch656.py`, `pwt/t_v656.py`: „W pobliżu” z włączonym „Ukryj zamknięte” – gdy w kategorii zostało mniej niż 3 miejsca: przycisk
  „Szukaj dalej – do 15 km” (apteki) / „do 20 km” (stacje, ładowarki) – jedno zapytanie Overpass (`nbFar`), wyniki dopisane do listy
  (bez powtórzeń, `nbEl` – wspólne z `nbLoad`), ta sama kategoria wybrana; komunikat „wszystkie do 15 km są zamknięte”; błąd – „spróbuj jeszcze raz”
- 657 `jz/patch657.py`, `pwt/t_v657.py`: planer z zaplanowaną godziną wyjazdu – cel zamknie się przed przyjazdem (napis z 636): dopisek
  „; wyjazd do ok. 19:22, by zdążyć przed zamknięciem” (zamknięcie − czas jazdy − 10 min), tylko gdy ta godzina jeszcze nie minęła
- 658 `jz/patch658.py`, `pwt/t_v658.py`: wyszukiwarka – wpisane „apteka”, „stacja (paliw)”, „tankowanie”, „ładowarka”, „parking”, „MOP” (`srchCatK`:
  początki słów, bez „stacja kolejowa”, „ul. …”) → nad podpowiedziami (osobny `#srchCat`, podpowiedzi bez zmian) skrót „Apteki w pobliżu” /
  „Stacje paliw po drodze”…; dotknięcie – pole puste, lista z wybraną kategorią (`pdWant`, także po wczytaniu „W pobliżu”); bez skrótu, gdy
  kategorii nie ma na liście albo wiadomo, że jest pusta
- 659 `jz/patch659.py`, `pwt/t_v659.py`: „Co nowego” (652–658)
- testy zmienione: `pwt/t_v636.py` (od 657 napis może mieć dopisek „; wyjazd do ok. …”), `pwt/t_v488.py` (data „1.01” – miesiąc dwucyfrowo; test
  zakładał „1.1” i zawodził, gdy sprawdzany dzień wypadał w styczniu–wrześniu); sondy `pwt/x656coll.py` (nakładanie przycisków z pigułką godzin),
  `pwt/x657shots.py` (zdjęcia ekranów), `pwt/x659land.py` (okno godzin poziomo)

Regresja na 659 (429 plików testów + 7 starszych): 3733/3734 – jedyny błąd t_v488 (błąd testu, opisany wyżej; po poprawce 12/12 trzy razy na 659 i na 488);
axe (6 sond × dzień/noc): bez naruszeń; przegląd błędów na całej trasie: 0 błędów; nakładanie przycisków: te same 31 znanych co na 648 (bez pigułki godzin).

## Wersje 660–667 – godziny otwarcia na listach w święta, przygaszone ikonki, przystanki w planerze, „Zadzwoń”; większe okna; koszt paliwa

- 660 `jz/patch660.py`, `pwt/t_v660.py`: `ohLine` – stan do list; święto bez reguły PH: szary dopisek „święto – godziny niepewne”
  („przyjazd w święto – godziny niepewne” na liście „Po drodze”) zamiast pustki – „W pobliżu”, „Po drodze”, ulubione, ostatnie cele, okienko
  ikonki na mapie; z regułą PH i w zwykłe dni – bez zmian
- 661 `jz/patch661.py`, `pwt/t_v661.py`: mapa – ikonka stacji / ładowarki / MOP-u / parkingu przy celu przygaszona (×0,42), gdy miejsce będzie
  zamknięte w chwili dojazdu (`poiShut`, wynik pamiętany 30 s – rysowanie co klatkę bez liczenia godzin); w legendzie „Znaki na mapie” – opis
- 662 `jz/patch662.py`, `pwt/t_v662.py`: planer – przystanek po drodze z godzinami: „Przystanek Stacja Testowa: zamknięte, gdy dojedziemy –
  otwarcie jutro o 06:00” (stan w chwili dojazdu do przystanku: `projRoute` + `routeT`), dotknięcie – tydzień z godziną dojazdu; test z własnym
  OSRM (dwa odcinki)
- 663 `jz/patch663.py`, `pwt/t_v663.py`: okno „Godziny otwarcia” – „Zadzwoń: +48 71 123 45 67” (link `tel:`), gdy w OSM jest numer (`telOf`:
  phone / contact:phone / contact:mobile, pierwszy z kilku, 9–13 cyfr); numery zbierane przy wczytywaniu list (`nbEl`, `loadPoi`) i razem z godzinami
  (`ohFetch`, `ohFetchMany` → `OHX`); przystanek dodany z podglądu w czasie jazdy („Dodaj przystanek”) niesie godziny i numer obiektu
- 664 `jz/patch664.py`, `pwt/t_v664.py`: okna (`#dlg`: pytania, godziny otwarcia, „Co nowego”) przy większym rozmiarze interfejsu – `zoom` całej
  nakładki (jak wyszukiwarka – okno mieści się w ekranie): „większy” ×1,1, „największy” ×1,2; małe ekrany i poziomo ×1,05 / ×1,1; test: 9 rozmiarów
  ekranu – okno w ekranie, przycisk widoczny, wiersze godzin w oknie
- 665 `jz/patch665.py`, `pwt/t_v665.py`: planer – paliwo (energia) na resztę trasy i koszt (`fuelNeed`: długość × spalanie / 100, × cena):
  „⛽ Zasięg ok. 667 km · do celu 20 km · na trasę ok. 1,5 l (ok. 9,3 zł)”; bez baku – „⛽ Na trasę ok. …”; nowe pole „Cena paliwa (zł/l)” /
  „Cena energii (zł/kWh)” w opcjach paliwa (zapis w `fuel.price`)
- 666 `jz/patch666.py`, `pwt/t_v666.py`: podsumowanie po dojechaniu do celu – „Paliwo (szacunkowo): ok. 9,4 l · ok. 58 zł” (`tripFuel`: przejechana
  droga × spalanie, × cena; elektryczne – „Energia … kWh”); bez spalania albo poniżej 500 m – bez wiersza
- 667 `jz/patch667.py`, `pwt/t_v667.py`: „Co nowego” (660–666)
- testy: `pwt/ohdlg.py` – sprawdzenie układu okna uwzględnia powiększenie okna (664); sondy `pwt/x656prof.py` (profil jazdy przy procesorze 4× wolniejszym:
  85% czasu to praca przeglądarki poza skryptem – rysowanie płótna bez karty graficznej w trybie testowym), `pwt/x661dbg.py` (położenie ikonek na ekranie)
- przed regresją na 667: „małpa” (2 ziarna po 150 kroków, x379 – 200 kroków): bez błędów; nakładanie przycisków: te same 31 znanych

Regresja na 667 (437 plików testów + 7 starszych): 3798/3798; axe (6 sond × dzień/noc): bez naruszeń; przegląd błędów na całej trasie: 0 błędów.

## Wersje 668–671 – ukryte zamknięte miejsca, koszt paliwa przy trasach, stan celu po dojechaniu

- 668 `jz/patch668.py`, `pwt/t_v668.py`: „W pobliżu” i „Po drodze” z włączonym „Ukryj zamknięte” – pod listą „Ukryto 5 zamkniętych miejsc”
  (`pdHidNote`, liczba schowanych w kategorii, odmiana); pusta lista z komunikatem – bez napisu
- 669 `jz/patch669.py`, `pwt/t_v669.py`: planer – przy każdej trasie „· paliwo ok. 58 zł” / „· prąd ok. 12 zł” (`altFuel`: długość × spalanie × cena);
  zmiana spalania, ceny albo napędu od razu przelicza karty tras
- 670 `jz/patch670.py`, `pwt/t_v670.py`: po dojechaniu – pasek „Na miejscu”: „… · teraz zamknięte – otwarcie jutro o 08:00” albo „… · otwarte do 20:00”
  (zamyka się w ciągu godziny) – `ohArrived`, dopisek tylko, gdy napis „Na miejscu” wciąż ten sam (12 s)
- 671 `jz/patch671.py`, `pwt/t_v671.py`: „Co nowego” (668–670)
- sonda `pwt/x668drive.py` (zdjęcia ekranu jazdy: trasa, jazda, „Przed nami”, przegląd trasy; 7 rozmiarów) – bez usterek do poprawy

Regresja na 671 (441 plików testów + 7 starszych): 3823/3823; axe (6 sond × dzień/noc): bez naruszeń; przegląd błędów na całej trasie: 0 błędów.

## Wersje 672–674 – puste kategorie „W pobliżu” i skrócona pigułka godzin

- 672 `jz/patch672.py`, `pwt/t_v672.py`: „W pobliżu” – stacje paliw i apteki (ładowarki przy aucie elektrycznym) mają kafelek także bez żadnego miejsca
  w zasięgu („Apteki 0”, `nbKeep`); w nim „Brak aptek w promieniu 3 km.” i „Szukaj dalej – do 15 km” (bez włączania „Ukryj zamknięte”); po
  szukaniu bez wyników – „Brak … w promieniu 20 km.”; gdy w pobliżu nie ma nic – dawny napis „W pobliżu nie ma …” i kafelki; skrót w wyszukiwarce
  („apteka”) także przy pustej kategorii
- 673 `jz/patch673.py`, `pwt/t_v673.py`: podgląd miejsca – pigułka godzin, która nie mieści się obok „Prowadź tutaj” (poziomo, największy
  interfejs), zostaje jako sama ikonka zegara w kolorze stanu (`cmp`; pełny napis w `aria-label`); dotąd znikała
- 674 `jz/patch674.py`, `pwt/t_v674.py`: „Co nowego” (672–673)
- testy zmienione (672: kafelki „Stacje paliw 0” / „Apteki 0”): `pwt/t_v268.py` (dopuszcza „Apteki”, klika pierwszy niepusty kafelek), `pwt/t_v352.py`
  (dopuszcza „Apteki”); obie przechodzą na 671 i 674
- sondy `pwt/x672first.py` (pierwsze uruchomienie, czysta pamięć) i `pwt/x672set.py` (wszystkie działy ustawień, dzień/noc, 320×568) – bez usterek

Regresja na 674 (444 pliki testów + 7 starszych): 3847/3847; axe (6 sond × dzień/noc): bez naruszeń; przegląd błędów na całej trasie: 0 błędów.

## Wersje 675–676 – czynna wtedy apteka / stacja zamiast zamkniętego celu

- 675 `jz/patch675.py`, `pwt/t_v675.py`: planer – cel z rodzajem z OSM apteka albo stacja paliw (`OHX` zapamiętuje teraz `amenity` obok telefonu),
  zamknięty w chwili przyjazdu: „Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu” z przyciskiem „Prowadź tam” (`ohAlt`: Overpass
  `around:6000` z `opening_hours`, najbliższa celu czynna jeszcze co najmniej 20 min po przyjeździe; jedno zapytanie na cel – planer odświeża się
  co minutę); „Prowadź tam” działa jak wybór celu z podpowiedzi (trasa zostaje podglądem do „Jedź” – test pilnuje `planPend`, bez tego kolejny
  wybór celu w planerze nie wyznaczał trasy)
- 676 `jz/patch676.py`, `pwt/t_v676.py`: „Co nowego” (675)
- Poprawka testu `pwt/t_v508.py`: po podmianie godziny przyjazdu w zapisie „Wznowić trasę?” test wyłącza zapis na stronie przed odświeżeniem
  (co 15 s `arrChk` mógł nadpisać podmienioną godzinę godziną z pola „Przyjazd o”, gdy odświeżenie trwało dłużej – rzadki fałszywy błąd w regresji)

Regresja na 676 (446 plików): 3857/3860 – jedyne 3 niepowodzenia to opisany wyżej fałszywy błąd `t_v508` (po poprawce 7/7 trzy razy z rzędu na 676);
axe (6 sond × dzień/noc): bez uwag; przegląd błędów na całej trasie (x266soak): 0 błędów.


## Wersje 677–684 – czynna wtedy apteka w czasie jazdy, „Cel zamknięty” na kartach tras, godziny otwarcia w wynikach wyszukiwania, „Su[-1]”, „wkrótce zamknięcie”, e-winieta

- 677 `jz/patch677.py`, `pwt/t_v677.py`: w czasie jazdy komunikat „Cel może być zamknięty, gdy dojedziemy” (633) dla apteki albo stacji paliw – po chwili
  z dopiskiem „Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu.” i przyciskami „Nowy cel” / „OK” („Nowy cel” – jak z podglądu miejsca w
  czasie jazdy: planer z nowym celem i trasą); wyszukiwanie wspólne z planerem (`ohAltFind`, jedno zapytanie na cel); gdy rodzaj celu nie jest jeszcze
  znany (cel z godzinami z listy, np. po ponownym uruchomieniu) – najpierw dane celu z OSM; gdy odpowiedź przyjdzie już po zniknięciu komunikatu
  (do minuty) – ten sam komunikat jeszcze raz, z podpowiedzią (chyba że na ekranie jest coś ważniejszego); głos bez zmian
- 678 `jz/patch678.py`, `pwt/t_v678.py`: planer z kilkoma trasami – gdy jedna dojedzie przed zamknięciem celu, a inna (później) po nim: przy tej drugiej
  znaczek „Cel zamknięty” (`ohAltTags`); obie zdążą, obie nie albo szybsza przyjedzie przed otwarciem – bez znaczków
- 679 `jz/patch679.py`, `pwt/t_v679.py`: wyniki wyszukiwania (wyszukiwarka na mapie i pole celu w planerze) – pod nazwą miejsca stan godzin otwarcia
  teraz („otwarte do 20:00”, „zamknięte – otwarcie jutro o 08:00”), jak w ostatnich celach (`sugOh`); jedno wspólne zapytanie dla wszystkich wyników,
  dopiero gdy wyniki stoją 0,7 s; kolejne wyszukiwania tych samych miejsc – z pamięci
- 680 `jz/patch680.py`, `pwt/t_v680.py`: parser godzin otwarcia (`ohParse`) – n-ty dzień tygodnia w miesiącu („Su[-1]” – ostatnia niedziela, „Sa[1,3]”,
  „Su[1-2]”, także z miesiącami, np. „Jan,Apr,Jun,Aug Su[-1] 10:00-16:00” – niedziele handlowe; `ohNth`) i dwukropek po dniach tygodnia („Mo-Fr: 08:00-16:00”);
  dotąd takie wpisy nie dawały żadnych godzin; zapisy z przesunięciem („Su[-1] -1 day”), zakresem dni z „[n]” i „[6]” – nadal bez godzin.
  Parser sprawdzony też poza przeglądarką (Node): 22 przypadki z `t_v624` i 22 nowe, 200 000 losowych zapisów bez wyjątku
- 681 `jz/patch681.py`, `pwt/t_v681.py`: „wkrótce zamknięcie” – miejsce otwarte, które zamyka się w ciągu godziny (od teraz albo od chwili przyjazdu),
  ma stan na pomarańczowo (#a15c00, w nocy #f5b14c; pigułka #fdf0dc/#8a4b00): listy „W pobliżu” i „Po drodze”, ulubione, ostatnie cele, wyniki
  wyszukiwania, pigułka w podglądzie miejsca, „Cel: …” w planerze (`ohSoon`, atrybut `data-soon` – tekst i klasy bez zmian); opis pigułki dla
  czytnika ekranu z minutami do zamknięcia, odświeżany bez przebudowy (bez ponownego odczytu co minutę)
- 682 `jz/patch682.py`, `pwt/t_v682.py`: e-winieta w planerze – gdy wybrana trasa prowadzi płatną (klasa „toll” z serwera tras, `toll=yes` w OSM) drogą
  D… / R… (Czechy, Słowacja) albo M… w granicach Węgier – notatka „potrzebna jest e-winieta, kupiona przed wjazdem na płatny odcinek” z oficjalnymi
  sklepami (edalnice.cz, eznamka.sk) (`vigOf`, `vgNote`, `#vginfo`); polskie odcinki płatne (A…, S…), płatna M1 poza Węgrami i drogi bez opłat
  (np. chorwackie D…) – bez notatki
- 683 `jz/patch683.py`, `pwt/t_v683.py`: e-winieta w czasie jazdy – lista „Przed nami”: „Płatna droga D1 · e-winieta – Czechy, Słowacja” (`slVig`,
  `vigRef`), „co przed nami” słownie; ok. 20 km wcześniej jednorazowe przypomnienie na ekranie i krótko głosem (`vgAhead`; ta sama droga – nie
  częściej niż co 3 h)
- 684 `jz/patch684.py`, `pwt/t_v684.py`: „Co nowego” (677–683)
- Poprawka testu `pwt/t_v677.py`: przypadek „cel innego rodzaju (piekarnia)” sprawdza zapis wszystkich komunikatów zamiast tego, co akurat widać
  na ekranie (pod obciążeniem komunikat potrafił zniknąć, zanim test zajrzał – fałszywy błąd w regresji); po poprawce 8/8 trzy razy z rzędu na 684

Regresja na 684 (461 plików): 3930/3931 – jedyne niepowodzenie to opisany wyżej fałszywy błąd `t_v677`; axe (6 sond × dzień/noc): bez uwag;
przegląd błędów na całej trasie (x266soak): 0 błędów.


## Wersje 685–688 – e-winieta: „Trasa bez dróg płatnych” i znaczek na kartach tras; ograniczenia prędkości za granicą

- 685 `jz/patch685.py`, `pwt/t_v685.py`: notatka o e-winiecie w planerze jako ramka z przyciskiem „Trasa bez dróg płatnych” (włącza „Bez dróg
  płatnych” – opcja zapisana – i od razu liczy trasę od nowa z wykluczeniem dróg płatnych, jak przełącznik w „Więcej opcji”); gdy opcja jest już
  włączona, a trasa wciąż prowadzi drogą z e-winietą – sama notatka; linki w ramce w dzień ciemniejsze (#1558b0 – test kontrastu wykrył
  3,98 przy kolorze akcentu na szarym tle)
- 686 `jz/patch686.py`, `pwt/t_v686.py`: karty tras – znaczek „E-winieta” (opis: „Płatne drogi z e-winietą: D1”) przy trasie z płatną drogą
  z e-winietą; „Opłaty” tylko za inne odcinki płatne (`vigOf` liczy też km odcinków z e-winietą)
- 687 `jz/patch687.py`, `pwt/t_v687.py`: ograniczenia prędkości za granicą – `parseMax` zna domyślne limity krajów sąsiednich zapisane w OSM
  (CZ:urban 50, CZ:rural 90, CZ:trunk 110, CZ:motorway 130, SK:trunk 90, SK:motorway 130, DE:urban 50, DE:rural 100, HU:trunk 110, HU:motorway 130,
  AT:rural 100, AT:motorway 130, LT:rural 90, SI:trunk 110… – wartości z wiki OSM „Default speed limits”); `parseMaxL` – „none” i „DE:motorway”
  (bez ograniczenia) → bez znaku i bez zapowiedzi zmiany limitu (dotąd domyślne 120); autostrada bez tagu z oznaczeniem D… / M… – 130 (polskie
  A… – 140 jak dotąd); limity przy fotoradarach bez zmian
- 688 `jz/patch688.py`, `pwt/t_v688.py`: „Co nowego” (685–687)
- `pwt/x687shots.py`: zdjęcia planera z e-winietą na 320×568, 390×844 i 844×390, w dzień i w nocy (bez wychodzenia poza ramkę)
- Zmiana testu `pwt/t_v682.py`: tekst notatki porównywany bez przycisku z 685 (na 682 i 688 – 9/9)

Regresja na 688 (465 plików): 3957/3957; axe (6 sond × dzień/noc): bez uwag; przegląd błędów na całej trasie (x266soak): 0 błędów.


## Wersje 689–695 – kraje: winiety w Austrii, Słowenii i Szwajcarii, granice na trasie, limity prędkości według kraju; „Przed nami”: wkrótce zamknięcie celu

- 689 `jz/patch689.py`, `pwt/t_v689.py`: lista „Przed nami” – cel albo przystanek zamykany w ciągu godziny od przyjazdu: „przyjazd ok. 19:45 ·
  otwarte do 20:00” (dopisek na pomarańczowo, jak 681); przyjazd ponad godzinę przed zamknięciem – bez dopisku; po zamknięciu – jak dotąd
- 690 `jz/patch690.py`, `pwt/t_v690.py`: Ustawienia → Jazda i bateria: „Przypominaj o e-winiecie przed płatną drogą za granicą” (domyślnie
  włączone, zapamiętywane); wyłączone – bez przypomnienia na ekranie i głosem, pozycja na liście „Przed nami” i informacja w planerze zostają
- 691 `jz/patch691.py`, `pwt/t_v691.py`: kraje – obrysy PL, DE, CZ, SK, AT, HU, SI, CH, LT (Natural Earth 1:10m, domena publiczna; uproszczone do
  ok. 300 m w shapely, zakodowane jak „encoded polyline” z dokładnością 0,001°, ok. 17 kB): `ctryAt`, `ctryBd` (odległość od granicy), `ctrySure`
  (kraj tylko ≥ 1,5 km od granicy – obrysy mają dokładność ok. 1 km); 42 miejsca testowe (miasta, przejścia graniczne po obu stronach, morze,
  kraje spoza obsługiwanych), 20 000 zapytań ok. 50 ms; sprawdzone też poza przeglądarką (Node, `pwt/x691node/`)
- 692 `jz/patch692.py`, `pwt/t_v692.py`: winiety także w Austrii (A…, S…), Słowenii (A…, H…) i Szwajcarii (A…, N…) – kraj z obrysów w połowie
  (albo ćwierci) kroku trasy, tylko odcinki płatne według OSM; planer: „W Austrii (A1) potrzebna jest winieta… Oficjalny sklep: shop.asfinag.at.
  Uwaga: roczna i dwumiesięczna kupione przez internet są ważne dopiero od 18. dnia.” (Słowenia – evinjeta.dars.si, Szwajcaria – e-vignette.ch;
  sklepy sprawdzone w źródłach urzędowych), znaczek „E-winieta”; w czasie jazdy – przypomnienie i „Przed nami” („winieta – Austria”)
- 693 `jz/patch693.py`, `pwt/t_v693.py`: lista „Przed nami” – granice państw: „Wjazd do Czech” · „granica: Polska – Czechy” (`slBorders`: próbki
  co 500 m, miejsce przejścia połowieniem do ok. 50 m; „tam i z powrotem” w odstępie < 2 km – pomijane; kraje spoza obsługiwanych – bez pozycji);
  słownie „granica, wjazd do Czech”
- 694 `jz/patch694.py`, `pwt/t_v694.py`: limity prędkości według kraju – autostrada bez tagu (`limMw`): PL 140, CZ/SK/AT/HU/SI 130, CH 120, LT 130
  (XI–III 110), DE bez ograniczenia; szary znak domyślny (`limDefCtry`): poza zabudową DE/AT 100, CH 80, reszta 90; drogi szybkiego ruchu bez tagu
  za granicą – bez znaku; poza obsługiwanymi krajami – jak dotąd
- 695 `jz/patch695.py`, `pwt/t_v695.py`: „Co nowego” (689–694)
- Zmiana testu `pwt/t_v649.py`: przy przyjeździe mniej niż godzinę przed zamknięciem dopuszcza dopisek z 689 („· otwarte do 20:00”)
- Zmiana testu `pwt/t_v687.py`: od 694 autostrada „D1” bez tagu położona w Polsce (test we Wrocławiu) dostaje polskie 140 – kraj drogi ważniejszy od oznaczenia (na 687 i 695 – 9/9)
- Zmiana testu `pwt/t_v689.py`: godzina „przyjazd ok.” pochodzi z zegara telefonu, a godziny otwarcia – z czasu testu, więc test nie porównuje godziny

Wynik regresji na 695: 4003/4003 (473 testy, ok. 3 h); axe dzień i noc – bez uwag (6 sprawdzeń × 2); próba 26 km (x266soak) – 0 błędów (jak zwykle jeden złapany brak adresu z Photon).

## Wersje 696–701 – za granicą: limity przed granicą, kraje na trasie, przepisy (limity, opony zimowe), przejazdy bez polskiego rozkładu, fotoradary w Niemczech i Szwajcarii

- 696 `jz/patch696.py`, `pwt/t_v696.py`: ok. 3 km przed granicą państwa (granice z 693) – jednorazowe przypomnienie „Za 2,9 km: Czechy” ·
  „Limity prędkości: 50 w zabudowie, 90 poza, 130 na autostradach.” (wartości domyślne z wiki OSM „Default speed limits”, jak w 694; Niemcy –
  „na autostradach zwykle bez limitu (zalecane 130)”, Litwa – „od listopada do marca 110”) i krótko głosem „Za … wjazd do Czech.”; nie zasłania
  innego komunikatu (np. o e-winiecie) – czeka na następny odczyt
- 697 `jz/patch697.py`, `pwt/t_v697.py`: planer – przy trasie przez granicę w opisie trasy „ · kraje: Polska → Czechy → Austria” (po kolei, także po wyborze innej trasy; obrysy z 691,
  próbki co 1 km; kraj liczy się od ok. 2 km drogi, kraj celu – także krócej, gdy cel leży ponad 1,5 km od granicy; dłuższy odcinek poza znanymi
  krajami, np. przez Włochy czy Białoruś – bez listy, bo byłaby niepełna); sprawdzenie bez przeglądarki: `pwt/x691node/via.js`, `dip.js`
- 698 `jz/patch698.py`, `pwt/t_v698.py`: planer – przy trasie za granicę rozwijana ramka „Przepisy za granicą: Czechy, Austria” (kraje po kolei, bez
  Polski); dla każdego kraju limity prędkości (jak przed granicą, 696), a od listopada do połowy kwietnia zasady jazdy na oponach zimowych (Czechy
  1 XI–31 III przy śniegu, lodzie lub szronie i na drogach ze znakiem „Zimní výbava”; Austria 1 XI–15 IV przy warunkach zimowych; Niemcy – przy
  gołoledzi, śniegu, błocie pośniegowym lub szronie opony 3PMSF; Słowacja – przy warstwie śniegu, lodzie lub szronie; Słowenia 15 XI–15 III – zimowe
  albo letnie z łańcuchami; Litwa 10 XI–31 III; Węgry i Szwajcaria – bez zasady); zimą ramka rozwinięta, poza zimą zwinięta (dotknięcie rozwija);
  data – godzina wyjazdu z planera albo teraz; kraje bez daty w przepisach (Niemcy, Słowacja) – od 1 XI do 15 IV. Źródła: § 40a ustawy 361/2000 Sb.
  (Czechy, policie.gov.cz), § 38 ustawy 8/2009 Z.z. (Słowacja), KET pkt 230 (Litwa), Pravilnik o zimski opremi vozil (Słowenia, uradni-list.si),
  w Niemczech i Austrii – zasady sytuacyjne według komunikatów (StVO, KFG). Przy okazji usunięcie trasy czyści też notatki o e-winiecie, czynnej
  aptece/stacji i przystankach (zostawały ze starej trasy). Bez przeglądarki: `pwt/x691node/zima.js`
- 699 `jz/patch699.py`, `pwt/t_v699.py`: przejazdy kolejowe za granicą i przy granicy (`xAbrK`: 'ab' – kraj z obrysów 691 inny niż Polska, 'bd' – do
  ok. 2 km od granicy lądowej po obu stronach: 12 punktów na okręgu 2 km, morze się nie liczy; obrysy mylą się do ok. 1 km – np. Český Těšín
  wychodzi w Polsce – a przy granicy jeżdżą też pociągi sąsiadów, np. niemieckie do Świnoujścia) – rozkład jazdy w aplikacji jest tylko polski, więc gdy nie widać pociągów, zamiast
  „brak pociągów” jest „za granicą – bez rozkładu jazdy” albo „przy granicy – rozkład może być niepełny”: pasek przy dojeździe do przejazdu (dotąd
  „Brak pociągów pasażerskich w najbliższych 3 godzinach”), tablica przejazdu (dotąd „W ciągu 3 godzin nie ma kursów…” i „żaden pociąg … w ciągu
  20 minut”; z pociągiem z polskiego rozkładu – dopisek), obserwowane przejazdy, planer („Przejazdy kolejowe na trasie: 4 · za granicą: 2 – bez
  rozkładu jazdy”, prognoza tylko dla pozostałych), głos („kiedy najbliższy pociąg”, „kiedy najlepiej wyjechać”, „czy będę czekać na przejeździe”)
- 700 `jz/patch700.py`, `pwt/t_v700.py`: fotoradary w Niemczech i Szwajcarii – kierowcy nie wolno tam korzystać z ostrzeżeń o fotoradarach (Niemcy:
  § 23 ust. 1c StVO, 75 € i punkt, według ADAC dotyczy także nawigacji w telefonie; Szwajcaria – zakaz także ostrzegania), więc aplikacja ich tam nie
  pokazuje i nie ostrzega (`camBan` – kraj z obrysów 691): warstwa fotoradarów (mapa, „Przed nami”, zapowiedzi głosem), okienko znaku „Za 300 m
  fotoradar”; przed granicą (696) i w ramce „Przepisy za granicą” (698) – zdanie o zakazie; „czy są fotoradary?” w Niemczech – odpowiedź o zakazie.
  Przy okazji: wyłączone „Pokazuj fotoradary na mapie i ostrzegaj” wyłącza też okienko znaku fotoradaru (dotąd pokazywało się mimo wyłączenia)
- Zmiana testu `pwt/t_v698.py`: od 700 w ramce przy Niemczech i Szwajcarii jest też zdanie o fotoradarach
- 701 `jz/patch701.py`, `pwt/t_v701.py`: „Co nowego” (696–700)
- Zdjęcia `pwt/x698shots.py`: ramka „Przepisy za granicą” na 320×568, 390×844 (dzień i noc), 844×390 (dzień i noc) i przy największym interfejsie –
  nic nie wystaje, nagłówek ma 44 px wysokości (na 701: wszystkie OK)

Wynik regresji na 701: 4066/4066 (478 testów, ok. 3 h); wcześniej podzbiór 103 testów – 1036/1036; axe dzień i noc – bez uwag (7 sprawdzeń × 2, w tym nowy x701axe: planer z ramkami, tablice przejazdów za granicą i przy granicy, przypomnienie przed granicą); próba 26 km (x266soak) – 0 błędów; pamięć (x689mem, 3 okrążenia po 26 km) – przyrost sterty 2,3 MB, DOM +2 – bez wycieku.

## Wersje 702–706 – „Przepisy za granicą”: alkohol i czas; nowe kraje (Chorwacja, Włochy, Bośnia, Serbia, Rumunia, Bułgaria); e-winiety w Rumunii i Bułgarii; krótsze przypomnienie przed granicą

- 702 `jz/patch702.py`, `pwt/t_v702.py`: w ramce „Przepisy za granicą” (698) dla każdego kraju limit alkoholu (Czechy, Słowacja, Węgry – 0,0 ‰;
  Niemcy – 0,5 ‰, do 21 lat i w okresie próbnym 0,0 ‰; Austria i Szwajcaria – 0,5 ‰, początkujący 0,1 ‰; Słowenia – 0,5 ‰, początkujący 0,0 ‰;
  Litwa – 0,4 ‰, początkujący 0,0 ‰ – według zestawień z 2026 r.) i różnica czasu – Litwa „o godzinę później niż w Polsce” (liczona dla daty wyjazdu
  ze stref czasowych przeglądarki: Europe/Vilnius i Europe/Warsaw, więc zgadza się też w dni zmiany czasu); bez przeglądarki: `pwt/x691node/czas.js`
- Zmiana testu `pwt/t_v698.py`: od 702 w ramce także wiersz o alkoholu (i przy Litwie – o czasie)
- 703 `jz/patch703.py`, `pwt/t_v703.py`: więcej krajów w obrysach (Natural Earth 1:10m, tolerancja jak w 691): Chorwacja, Włochy, Bośnia i Hercegowina,
  Serbia, Rumunia, Bułgaria – nazwy („Wjazd do Chorwacji”), kraje na trasie, limity prędkości (przed granicą, w ramce, autostrada bez tagu: HR/IT/BA/RS/RO 130,
  BG 140; poza zabudową BA i RS 80; Serbia – 130 na autostradach według ustawy z 2018 r., wiki OSM podaje jeszcze 120), oznaczenia „IT:urban” itp.,
  alkohol (Chorwacja 0,5 ‰, do 24 lat 0,0 ‰; Włochy 0,5 ‰, początkujący i do 21 lat 0,0 ‰; Bośnia 0,3 ‰; Serbia 0,2 ‰; Rumunia 0,0 ‰; Bułgaria
  0,5 ‰ – Your Europe i zestawienia z 2026 r.), opony zimowe w ramce (Włochy i Chorwacja 15 XI–15 IV na oznaczonych drogach, Serbia 1 XI–1 IV przy śniegu
  i lodzie, Rumunia przy śniegu, lodzie lub szronie, Bułgaria – bieżnik co najmniej 4 mm 15 XI–1 III; Bośnia – źródła podają różne daty, bez zdania),
  różnica czasu (Rumunia, Bułgaria – o godzinę później). Wszystkie obrysy z pasem morza ok. 4–5 km przy
  brzegu (bufor 0,045° minus ląd innych krajów z buforem 0,0225°, `pwt/x691node/obrysy_build2.py`): uproszczony brzeg nie „ucina” Splitu, Wenecji,
  Konstancy ani Helu; granice lądowe jak w 691 (przy granicy dokładność ok. 1 km – np. Gorizia wychodzi w Słowenii). Bez przeglądarki:
  `pwt/x691node/kraje2.js` (miasta, wybrzeża, trasy, limity, czas)
- Zmiana testów `pwt/t_v691.py` (od 703 Vipiteno – Włochy, Zagrzeb – Chorwacja) i `pwt/t_v697.py` (od 703 Wrocław → Wenecja: „kraje: … → Włochy”)
- 704 `jz/patch704.py`, `pwt/t_v704.py`: e-winiety w Rumunii (rovinieta – drogi krajowe, erovinieta.ro) i Bułgarii (autostrady i drogi krajowe, bgtoll.bg) –
  kraj z obrysów: w planerze zdanie z oficjalnym sklepem (bez przycisku „Trasa bez dróg płatnych” – winieta obowiązuje na całej sieci dróg krajowych),
  znaczek „E-winieta” na karcie trasy, przed granicą w przypomnieniu (696) – zdanie o e-winiecie (od 1 X 2026 w Rumunii ciężarówki płacą za kilometry –
  TollRo; auta osobowe nadal z rovinietą)
- 705 `jz/patch705.py`, `pwt/t_v705.py`: przypomnienie przed granicą (696) krótsze – okienko ma najwyżej 4 linie, a przy limitach Rumunii z e-winietą
  i przy Niemczech z fotoradarami koniec był ucięty („…”; testy 696 i 700 sprawdzały tylko tekst przekazany do okienka, nie to, co widać). Teraz
  `bdTx`: „Limity: 50 w zabudowie, 90 poza, 130 na autostradach.” (bez dróg ekspresowych – pełne limity w ramce w planerze) i „Potrzebna e‑winieta
  (rovinieta).” albo „Fotoradary: bez ostrzeżeń (zakaz).”; test sprawdza okienko dla 15 krajów na ekranach 320×568 i 390×844 (scrollHeight)
- Zmiana testów `pwt/t_v696.py`, `pwt/t_v700.py`, `pwt/t_v703.py`, `pwt/t_v704.py`: od 705 krótszy tekst przypomnienia
- 706 `jz/patch706.py`, `pwt/t_v706.py`: „Co nowego” (702–705)

Wynik regresji na 706: 4100/4100 (483 testy, ok. 3 h); wcześniej podzbiór 24 testów – 189/189; axe dzień i noc – bez uwag (7 sprawdzeń × 2); próba 26 km (x266soak) – 0 błędów; pamięć (x689mem, 3 okrążenia po 26 km) – sterta bez przyrostu (−4,5 MB), DOM +2 – bez wycieku.

## Wersje 707–711

- 707 `jz/patch707.py`, `pwt/t_v707.py`: ograniczenia prędkości zależne od pory dnia – `maxspeed:conditional` z warunkiem czasowym (np. holenderskie
  autostrady „100 @ (06:00-19:00)”, ulice przy szkołach „30 @ (Mo-Fr 07:00-17:00)”, niemieckie „120 @ (22:00-06:00)”): `spCond` (parser godzin otwarcia
  `ohP`), `spCondV` (stan co najwyżej co 30 s), `spPick` – najpierw limit z warunku, który obowiązuje teraz; warunki pogodowe i dla rodzaju pojazdu
  („wet”, „hgv”, „trailer”…) – pomijane
- 708 `jz/patch708.py`, `pwt/t_v708.py`: kraje na drodze na zachód i północ – Holandia, Belgia, Luksemburg, Dania, Francja (Natural Earth 1:10m, ta sama
  tolerancja 0,003° i pas morza jak w 703; Francja i Holandia – tylko część europejska; obrysy 15 wcześniejszych krajów – bez zmian, sprawdzone):
  `W708=1 OUTJ=… python3 pwt/x691node/obrysy_build2.py 0.045`. Nazwy, kraje na trasie, granice i przypomnienie przed granicą, limity w ramce i w okienku
  (Holandia: 130 na autostradach, w godz. 6–19 zwykle 100 – Rijkswaterstaat; Belgia: poza zabudową 70 we Flandrii i 90 w Walonii, w Brukseli 30;
  Luksemburg: w deszczu 110; Dania: 80 na drogach ekspresowych, 130 na autostradach – færdselsloven § 42; Francja: 80 poza zabudową, w deszczu 110 na
  autostradach), autostrada bez tagu maxspeed (Belgia 120; Luksemburg, Dania, Francja 130; Holandia – bez znaku, bo limit zależy od pory i znaków), poza
  zabudową bez tagu (Holandia, Dania, Francja 80; Luksemburg 90; Belgia – bez znaku: region nieznany; w Brukseli i do 10 km od centrum – bez szarego znaku
  w zabudowie, bo zwykle 30), oznaczenia „BE-VLG:rural” (70), „BE-WAL:rural” (90), „BE-BRU:urban” (30), „FR:zone30”, „DK:rural” itp., alkohol (Your Europe:
  Holandia 0,5 ‰, prawo jazdy krócej niż 5 lat – 0,2 ‰; Belgia 0,5 ‰, zawodowi 0,2 ‰; Luksemburg 0,5 ‰, początkujący i zawodowi 0,2 ‰; Dania 0,5 ‰;
  Francja 0,5 ‰, prawo jazdy krócej niż 3 lata – 0,2 ‰), opony zimowe (Luksemburg – przy warunkach zimowych, M+S albo symbol alpejski, guichet.public.lu;
  Francja – 1 XI–31 III w górach na drogach ze znakiem: 3PMSF albo łańcuchy/skarpety), fotoradary (Francja – zakaz ostrzeżeń o miejscach fotoradarów,
  dozwolone tylko ogólne „strefy niebezpieczne”; w Holandii, Belgii, Luksemburgu i Danii ostrzeżenia dozwolone). Bez przeglądarki:
  `pwt/x691node/kraje3.js` (miasta, wybrzeża, miejsca przy granicach – informacyjnie, trasy, limity, alkohol, zima, fotoradary, czas, przejazdy za granicą)
- 709 `jz/patch709.py`, `pwt/t_v709.py`: ramka „Przepisy za granicą” – wiersz „Strefy w miastach:” (`LEZ_C`): Niemcy – Umweltzone, zielona naklejka
  (UBA: ok. 35 stref), Francja – ZFE, Crit’Air tylko z certificat-air.gouv.fr (likwidację stref uchylił Conseil constitutionnel 21 V 2026), Belgia – LEZ
  w Antwerpii, Gandawie i Brukseli, bezpłatna rejestracja auta z zagraniczną rejestracją (stad.gent), Holandia – strefy dla aut z silnikiem Diesla
  (Amsterdam, Arnhem, Haga, Utrecht), Dania – Diesel: filtr albo Euro 5, auta sprzed 2011 r. – zgłoszenie (miljoezoner.dk), Włochy – ZTL
- Zmiana testów `pwt/t_v698.py` (od 709 – wiersz o strefach przy Niemczech) i `pwt/t_v702.py` (ramka według wersji pod testem, nie stale 702)
- 710 `jz/patch710.py`, `pwt/t_v710.py`: korytarz życia – `lanesDir` (pasy w kierunku jazdy z tagów lanes, lanes:forward/backward; autostrada bez tagu
  – 2), `rgCheck` (w `follow`): na autostradzie albo drodze ekspresowej (trunk z motorroad=yes) z co najmniej 2 pasami w naszym kierunku – po szybkiej jeździe (≥ 50 km/h w ciągu
  3 min) co najmniej 12 s poniżej 15 km/h: okienko „🚑 Korek – korytarz życia” i głos; nie częściej niż co 20 min; do 1,5 km od bramek znanych z trasy – bez (kolejka do bramek); tylko Polska (od 6 XII 2019 –
  GDDKiA), Niemcy, Austria, Słowenia, Słowacja, Węgry, Luksemburg (ÖAMTC, ADAC – lewy pas do lewej, pozostałe do prawej; w Czechach, Szwajcarii,
  Chorwacji i Belgii źródła się różnią – bez okienka); ustawienie „Przypominaj o korytarzu życia w korku na autostradzie” (Jazda i bateria)
- 711 `jz/patch711.py`, `pwt/t_v711.py`: „Co nowego” (707–710)
- `pwt/x691node/limity.js` – od 707 i 710 dołącza `spCond` i `lanesDir` (wołane przez `spEntry`)

Wynik regresji na 711: 4152/4153 (488 testów, ok. 3,3 h) – jedyny błąd: t_v243 (jedna klatka animacji przy oddalaniu w 3D+ pokazała 8 px nieba), po powtórzeniu dwa razy 31/31 – zmiany 707–711 nie dotyczą rysowania mapy; wcześniej podzbiór 41 testów – 389/389; axe dzień i noc – bez uwag (7 sprawdzeń × 2); próba 26 km (x266soak) – 0 błędów.

## Wersje 712–714

- 712 `jz/patch712.py`, `pwt/t_v712.py`: terminy auta – w ustawieniach (Samochód) pola daty „Koniec OC” i „Termin przeglądu” (`dtOC`, `dtPrz`);
  `dtCheck`: od 14 dni przed terminem do 30 dni po nim raz dziennie okienko „📅 Koniec OC za 5 dni” / „jutro” / „dziś” / „OC – termin minął wczoraj”
  (przegląd tak samo), z datą („Termin: 12 stycznia 2027.”); nie w czasie jazdy (> 3 m/s), nie przy otwartych ustawieniach, oknach i innych okienkach
  (wtedy przy następnym sprawdzeniu); sprawdzenie od 20 s po starcie co 5 s przez 10 min, potem co 10 min; jedno okienko naraz; zmiana daty kasuje stan
  przypomnienia (`dtSaid`), który nie trafia do kopii danych (daty – tak)
- 713 `jz/patch713.py`, `pwt/t_v713.py`: ramka „Przepisy za granicą” – adresy w wierszu „Strefy w miastach:” jako linki (`LEZ_URL`):
  certificat-air.gouv.fr (jedyna oficjalna strona naklejek Crit’Air – service-public.gouv.fr) i miljoezoner.dk/en; kolor jak linki w ramce e-winiety
  (685), test liczy kontrast na tle ramki (dzień i noc)
- 714 `jz/patch714.py`, `pwt/t_v714.py`: „Co nowego” (712–713)

- Regresja na v714: 491 testów, 4167/4169 sprawdzeń. Dwa niepowodzenia z winy testów: t_v619 – sprawdzał dokładny koniec listy kluczy pomijanych w kopii danych (712 dopisał dtSaid), t_v609 – wyścig z pobieraniem danych o strefach przy starcie strony (gdy start trwał ponad 6 s); oba testy poprawione, na v714: 8/8 i 17/17. axe (dzień i noc) – bez uwag; długa jazda – 0 błędów (1 złapany błąd sieci Photon).

## Wersje 715–719

- 715 `jz/patch715.py`, `pwt/t_v715.py`: Łotwa, Estonia, Finlandia, Szwecja, Norwegia – obrysy (Natural Earth 1:10m, pas morza, Norwegia bez Svalbardu;
  Wyspy Alandzkie – własne przepisy, poza obsługiwanymi), korytarze mostów i tuneli przez Wielki Bełt i Sund (granica 5,3 km od brzegu Szwecji);
  nazwy, limity (Your Europe, Transpordiamet, LVC: Estonia latem 100–120 na drogach z rozdzielonymi jezdniami, Łotwa 100–110 i 120 na drodze szybkiego
  ruchu), alkohol, opony zimowe (Traficom: Finlandia 1 XI–31 III, 3PMSF), czas (LV, EE, FI +1 h); autostrada bez tagu – tylko Szwecja 110;
  wyraźnie poza obsługiwanymi krajami (> 3 km od obrysów) – bez szarego znaku z polskimi limitami; node: `pwt/x691node/kraje4.js`
- 716 `jz/patch716.py`, `pwt/t_v716.py`: wiersz „Opłaty drogowe:” (`TOLL_C`) – Norwegia (AutoPASS, rejestracja na epass24.com bez opłaty za ustalenie
  właściciela – autopass.no) i Szwecja (opłata kongestyjna, mosty w Motali, Sundsvall, Skurubron – rachunek z EPASS24); link jak w 713
- 717 `jz/patch717.py`, `pwt/t_v717.py`: limity sezonowe – `maxspeed:conditional` „@ winter” (Finlandia od 1 XI, znaki zmienne od 1 XII, do 31 III
  – Väylävirasto; gdzie indziej XII–II), dawny `maxspeed:seasonal:winter`, okresy w roku („Nov-Mar”); tylko niższy od zwykłego; przełom pór roku
  – szary znak bez upomnień i bez zapowiedzi (`spUnc`)
- 718 `jz/patch718.py`, `pwt/t_v718.py`: promy (OSRM `mode: ferry`) – kroki „ferry” / „ferry_out”, „ · prom 10 h 30 min” na karcie trasy, paliwo bez
  rejsu, „kraje” bez „nieznanego kraju” na morzu pod promem, bez przeliczania trasy w czasie rejsu (do 20 km od linii promu); node: `pwt/x691node/prom.js`
- 719 `jz/patch719.py`, `pwt/t_v719.py`: „Co nowego” (715–718)

- Regresja na v719: 496 testów, 4243/4243 sprawdzeń (wcześniej podzbiór 39 testów 413/413); axe (dzień i noc) – bez uwag; długa jazda – 0 błędów (1 złapany błąd sieci Photon).

## Wersje 720–722

- 720 `jz/patch720.py`, `pwt/t_v720.py`: Grecja i Macedonia Północna – obrysy (Natural Earth 1:10m, Grecja z większymi wyspami); limity (Grecja – Your
  Europe; Macedonia Północna – poza zabudową 80 albo 90, źródła się różnią: bez szarego znaku), alkohol, zima (Grecja – łańcuchy przy śniegu i lodzie,
  X–IV gdzie zarządzą władze; Macedonia 15 XI–15 III opony zimowe albo łańcuchy), czas (Grecja +1 h); `GC_C` – Zielona Karta (Macedonia Północna
  poza porozumieniem o tablicach – MSZ Serbii, RAC): wiersz w ramce i „Potrzebna Zielona Karta.” w przypomnieniu przed granicą; node:
  `pwt/x691node/kraje5.js`
- 721 `jz/patch721.py`, `pwt/t_v721.py`: `slBorders` – przerwa nad morzem pod odcinkiem promowym daje przejście granicy (fe: 1) przy pierwszym punkcie
  kraju docelowego; „Przed nami”: „prom: Polska – Szwecja”; przypomnienie ok. 3 km wcześniej
- 722 `jz/patch722.py`, `pwt/t_v722.py`: „Co nowego” (720–721)

- Regresja na v722: 499 testów, 4268/4268 sprawdzeń (podzbiór 24 testów – 229/229); axe (dzień i noc) – bez uwag; długa jazda – 0 błędów (1 złapany błąd sieci Photon).

## Wersje 723–725

- 723 `jz/patch723.py`, `pwt/t_v723.py`: Czarnogóra i Albania – obrysy (Natural Earth 1:10m; Kosowo poza obsługiwanymi); Czarnogóra: 50/80/100,
  autostrada według znaków (źródła się różnią – bez szarego znaku), alkohol 0,3 ‰, zima 15 XI – koniec III, Zielona Karta niepotrzebna (od 2 VIII
  2021); Albania: 40 w zabudowie (szary znak 40), 80 poza (główne drogi 90), 90 / 110, alkohol 0,1 ‰, zima XI–IV, Zielona Karta potrzebna (`GC_C`);
  node: `pwt/x691node/kraje6.js`; t_v720 – od 723 Tirana i Podgorica w obrysach
- 724 `jz/patch724.py`, `pwt/t_v724.py`: karta trasy w planerze – znaczek „Zielona Karta” (styl jak „E-winieta”, podpowiedź z krajami z `GC_C`)
- 725 `jz/patch725.py`, `pwt/t_v725.py`: „Co nowego” (723–724)

Regresja na v725: 502 testy, 4292/4293 (t_v527 – jedno sprawdzenie zależne od czasu, przy powtórce 10/10); axe (dzień i noc) bez naruszeń; soak 0 błędów.

## Wersje 726–731

- 726 `jz/patch726.py`, `pwt/t_v726.py`: Kosowo – obrys (Natural Earth 1:10m, `obrysy_build2.py` z `W726=1`); limity 50/80/110/130 (RAC, ACV),
  autostrada bez tagu 130, poza zabudową 80; alkohol i zima – bez wiersza (źródła się różnią); nowe wiersze ramki: „Ubezpieczenie:” (`INS_C` – Kosowo poza
  systemem Zielonej Karty, ubezpieczenie graniczne – Rzecznik Finansowy) i „Uwaga:” (`WARN_C` – Serbia nie uznaje przejść Kosowa); przypomnienie przed
  granicą – „Potrzebne ubezpieczenie graniczne.”, Kosowo → Serbia – „Serbia może nie wpuścić z Kosowa…” (`bdTx(k, f)`); karta trasy – znaczek
  „Ubezpieczenie graniczne”; node: `pwt/x691node/kraje7.js`; t_v703, t_v720, t_v723, kraje2/5/6.js – od 726 Prisztina i Prizren w obrysach
- 727 `jz/patch727.py`, `pwt/t_v727.py`: „Przed nami” – przy „Wjedź na prom” czas rejsu (suma kolejnych kroków promowych z serwera tras)
- 728 `jz/patch728.py`, `pwt/t_v728.py`: jazda z przyczepą (Ustawienia → Samochód, domyślnie wyłączona; „Zestaw cięższy niż 3,5 t”): znak z limitem
  zestawu (`TRL_C`: Polska – art. 20 ust. 3 PoRD, 80 na autostradach, ekspresowych i dwujezdniowych z ≥ 2 pasami, 70 na innych; Niemcy, Czechy, Słowacja,
  Austria, Węgry, Słowenia, Chorwacja, Włochy – ÖAMTC, ADAC, ARBÖ) i znaczkiem przyczepy; w innych krajach – limit dla samochodu na szaro; upomnienia,
  zapowiedzi (`limAt`), przypomnienie przed granicą („Limity z przyczepą: …”) i wiersz „Z przyczepą:” w planerze; node: `pwt/x691node/przyczepa.js`
- 729 `jz/patch729.py`, `pwt/t_v729.py`: jazda z przyczepą – czas przejazdu (`trlDur`, `trlDurAll`): na każdym kroku średnia prędkość nie większa niż
  limit zestawu na autostradzie w kraju środka kroku (prom, kraj bez danych – bez zmian), trasy alternatywne od nowa po kolei; OSRM i TomTom
- 730 `jz/patch730.py`, `pwt/t_v730.py`: jazda z przyczepą – także Szwajcaria (80; 100 tylko z dopuszczeniem), Francja (do 3,5 t jak samochód – `a: null`;
  cięższy 80/90/90), Dania (80; cięższy 70 poza zabudową, ostrożnie 70 na ekspresowych), Holandia (80/90/90) – ÖAMTC, ADAC, france.fr
- 731 `jz/patch731.py`, `pwt/t_v731.py`: „Co nowego” (726–730)

Regresja na v731: 508 testów, 4366/4366; axe (dzień i noc) bez naruszeń; soak 0 błędów.

## Wersje 732–735

- 732 `jz/patch732.py`, `pwt/t_v732.py`: Grecja – od 1 I 2026 w zabudowie 30 km/h (ustawa 5209/2025; 50 na ulicach z co najmniej 2 pasami w jednym
  kierunku): `CTRY_LIM`, `CTRY_LIM_T`, `limDefCtry` (ulice osiedlowe i lokalne 30, główne w zabudowie – bez znaku), „GR:urban” → 30; node: kraje5.js (N732);
  t_v720 – od 732 nowe limity Grecji
- 733 `jz/patch733.py`, `pwt/t_v733.py`: jazda z przyczepą – Bośnia i Hercegowina, Serbia, Czarnogóra, Macedonia Północna (80; ARBÖ, ADAC, ACV), Bułgaria
  (70 / 100, ekspresowe ostrożnie 70; ACE, ADAC), Rumunia (80 / 90 / 120; ACE, ADAC), Litwa (90; Your Europe, ADAC, ACV), Łotwa (80 / 90; ACE, ACV, ADAC), Szwecja (80; ACE, Your Europe, ACV), Norwegia (80; ACE, ARBÖ, ADAC),
  Finlandia (80; ACE, ACV, karavaanarit.fi),
  Belgia (do 3,5 t jak samochód, cięższy 90 na autostradach – ACE, ACV; krótki opis `sb`), Luksemburg (75 / 90, ekspresowe ostrożnie 75 –
  visitluxembourg.com, ACL, ADAC, ACV); opis w ustawieniach – „w prawie wszystkich obsługiwanych krajach – poza Estonią, Grecją, Albanią i Kosowem”; node: przyczepa.js; t_v730 – od 733 nowy opis w ustawieniach
- 734 `jz/patch734.py`, `pwt/t_v734.py`: planer – „Trasa: … z przyczepą · …” (także „Wybrana trasa: …”)
- 735 `jz/patch735.py`, `pwt/t_v735.py`: „Co nowego” (732–734)

Regresja na wersji 735: 512 testów, 4393/4393; axe (dzień i noc) bez uwag; soak – 0 błędów (1 złapany błąd sieci Photon).
