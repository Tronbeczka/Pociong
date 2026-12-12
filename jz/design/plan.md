# Przebudowa wyglądu (od wersji 245) – plan i decyzje
Prośba (12.12.2026, 23:27): „Zrób wszystko żeby było zajebiste ui… przełomowe… profesjonalnie… najbardziej dopracowany projekt”.
Zasada: kolejne wersje, każda kompletna, przetestowana (własny test + regresja + przegląd zrzutów), opublikowana. Nie zmieniać działania – tylko wygląd
i czytelność (chyba że coś jest ewidentnie złe). Zachować identyfikatory elementów (testy, przeciąganie ikon, restack/fitUI).

## Kierunek: „Semafor”
- Temat: nawigacja samochodowa z ostrzeżeniami o pociągach na przejazdach kolejowych (Polska).
- Neutralny, grafitowy baner nawigacji (dzień i noc) – kolor tylko wtedy, gdy trzeba uważać: bursztyn (przejazd) i czerwień (pociąg).
  Zielony = „lampa” (mała), nie cała plansza. Białe litery na grafitowym tle – najlepszy kontrast; ostrzeżenia bardziej się wyróżniają.
- Bursztyn ostrzeżenia z CIEMNYM tekstem (dotąd biały na pomarańczowym ~3:1).
- Typografia: Barlow (tekst) + Barlow Semi Condensed 700 (liczby, nazwy ulic) – już osadzone.
- Jeden kształt przycisków: 50 px, zaokrąglenie 16 (kompas – koło), ta sama powierzchnia, obramowanie i cień.

## Tokeny (istniejące --u-* rozszerzone)
- dzień: --u-surf #fff, --u-surf2 #eef1f5, --u-ink #121a26, --u-ink2 #556070, --u-hair rgba(16,24,40,.10)
- noc: --u-surf #1c2129, --u-surf2 #2a303a, --u-ink #eef2f7, --u-ink2 #a6b0bd
- baner: --ban-ok #171c24→#202733, --ban-warn #ffb21e→#f59a0a (tekst #1d1400), --ban-bad #e8382f→#b51c15
- sygnały: --go #20a65a (noc #39d07c), --amber #f5a00a, --red #e23a30

## Fazy
1. v245 – ekran jazdy: baner (hierarchia: odległość 34 px, ulica 24 px, czasownik mały, „Potem” jako dolny pas banera), pasek
   stanu (#info), przyciski, prędkość/ograniczenie, pasek dolny, pasy ruchu, podgląd skrzyżowania, komunikaty.
2. v246 – panele: planowanie trasy, wyszukiwanie, ustawienia (jednolite wiersze), tablica przejazdu, zgłoszenia, okna dialogowe.
3. v247 – ostrzeżenia: stany przejazdu (odległość, pasek zbliżania), alarm, fotoradary.
4. v248 – mapa: znaczniki (przejazdy, sygnalizacja, pociągi, fotoradary, przystanki), linia trasy, strzałki manewrów, etykiety.
5. v249 – start, wprowadzenie, stany puste, animacje, dostępność; przegląd całości na wielu ekranach.
