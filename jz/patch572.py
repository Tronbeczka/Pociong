# Wersja 572: w trakcie wczytywania rozkładu jazdy napis u góry mówi, co się dzieje: „wczytuję rozkład jazdy (45%) – ostrzeżenia o pociągach
# za chwilę” zamiast „brak danych o pociągach – aplikacja nie ostrzeże” (dotąd przy pierwszym uruchomieniu każdego dnia przez kilka–kilkadziesiąt
# sekund wyglądało to jak awaria); po dotknięciu – wyjaśnienie. Gdy pobranie się nie uda – jak dotąd „brak danych o pociągach…”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    if(!gtfs&&!gKey&&!feedUrl)dq='brak danych o pociągach – aplikacja nie ostrzeże';",
    "    if(!gtfs&&!gKey&&!feedUrl){if(ttBusy){const pm=/(\\d+)%/.exec(($('gstat')||{}).textContent||'');dq='wczytuję rozkład jazdy'+(pm?' ('+pm[1]+'%)':'')+' – ostrzeżenia o pociągach za chwilę'}else dq='brak danych o pociągach – aplikacja nie ostrzeże'}   /* Wersja 572: w trakcie wczytywania – co się dzieje */")
rep("  if(/brak danych o pociągach/.test(tx)){const st=",
    "  if(/wczytuję rozkład jazdy/.test(tx))L.push('Aplikacja pobiera i przygotowuje rozkład jazdy pociągów (raz dziennie). Do tego czasu nie ostrzega przed pociągami – znaki przejazdów i ostrzeżenia o samych przejazdach już działają.');   /* Wersja 572 */\n  if(/brak danych o pociągach/.test(tx)){const st=")
rep('<span id="ver">wersja 571<','<span id="ver">wersja 572<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
