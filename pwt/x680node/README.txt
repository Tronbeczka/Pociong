Wersja 680: parser godzin otwarcia sprawdzany poza przeglądarką (Node, strefa Europe/Warsaw).
  cp cases680.json cases.json; TZ=Europe/Warsaw node run.js /tmp/app/v680.html   – przypadki (ohTxt(ohState(ohParse(s), t)) === oczekiwany tekst)
  TZ=Europe/Warsaw node fuzz.js                                                   – 200 000 losowych zapisów: parser i stan bez wyjątków
run.js wycina z pliku aplikacji kod od „const OH_WD=” do „const OHC=new Map()” (ohParse, plHol, ohNth, ohDay, ohState, ohTxt…) do /tmp/nodeoh/oh.js.
