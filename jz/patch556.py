# Wersja 556: bez internetu – jasny komunikat zamiast ogólników: żółty napis u góry zaczyna się od „brak internetu” (dotąd tylko
# „brak danych o pociągach … · problem z wczytaniem mapy – ponawiam”), po dotknięciu – wyjaśnienie, co działa bez sieci;
# błędy wyszukiwania i wyznaczania trasy mówią „brak internetu w telefonie”, gdy telefon jest offline (dotąd „brak połączenia
# z internetem albo serwer nie odpowiada”); ekran ładowania znika od razu, gdy nie ma internetu albo mapa się nie wczytała
# (dotąd zawsze czekał 7 s)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) netErr: offline – konkretnie
rep("function netErr(e){const m=String((e&&e.message)||e||'');return /Failed to fetch|NetworkError|Load failed|network|fetch|HTTP\\s?(5\\d\\d|429)|timeout|abort/i.test(m)?'brak połączenia z internetem albo serwer nie odpowiada – spróbuj za chwilę':m}",
    "function netErr(e){const m=String((e&&e.message)||e||'');return /Failed to fetch|NetworkError|Load failed|network|fetch|HTTP\\s?(5\\d\\d|429)|timeout|abort/i.test(m)?(navigator.onLine===false?'brak internetu w telefonie – spróbuj ponownie, gdy wróci zasięg':'brak połączenia z internetem albo serwer nie odpowiada – spróbuj za chwilę'):m}   /* Wersja 556: offline – konkretnie */")
# 2) napis u góry: „brak internetu” na początku, bez „problemu z wczytaniem mapy” (to skutek braku sieci)
rep("  const vh=!demo&&window.speechSynthesis?vHint():'';   // Wersja 172",
    "  const offP=off&&!demo&&!/brak internetu/.test(dq);   /* Wersja 556: brak internetu – na początku napisu, jako ostrzeżenie */\n  const vh=!demo&&window.speechSynthesis?vHint():'';   // Wersja 172")
rep("  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh);",
    "  $('info').classList.toggle('warn',(!!dq&&!soft)||!!vh||offP);")
rep("  const parts=[dq,vh,src,vec&&vecErr?(OWNER?vecErr:'problem z wczytaniem mapy – ponawiam'):'',",
    "  const parts=[offP?'brak internetu':'',dq,vh,src,vec&&vecErr&&!off?(OWNER?vecErr:'problem z wczytaniem mapy – ponawiam'):'',")
# 3) wyjaśnienie po dotknięciu
rep("  if(/brak danych o pociągach/.test(tx)){const st=",
    "  if(/(^| · )brak internetu( · |$)/.test(tx))L.push('Telefon nie ma teraz połączenia z internetem. Mapa pokazuje tylko to, co jest w pamięci telefonu (na przykład trasę pobraną do jazdy bez internetu), a dane o pociągach, przejazdach i korkach się nie odświeżają. Gdy połączenie wróci, aplikacja sama wczyta wszystko od nowa.');   /* Wersja 556: jak na napisie – najpierw brak internetu */\n  if(/brak danych o pociągach/.test(tx)){const st=")
# 4) ekran ładowania: bez internetu albo z mapą, która się nie wczytała – nie czekamy 7 s
rep("  const tick=setInterval(()=>{const dt=Date.now()-t0;if(dt>7000||(dt>(window.__spMin||1200)&&(window.gpsErr||window.gpsAfterIntro||(typeof last!=='undefined'&&last&&typeof vecData!=='undefined'&&vecData)||(provCam&&vecData)))){clearInterval(tick);hide()}},150);",
    "  const noNet=()=>{try{return !!((last||provCam)&&(navigator.onLine===false||vecErr))}catch(e){return false}};   /* Wersja 556: bez internetu albo mapa się nie wczytała – nie ma na co czekać */\n  const tick=setInterval(()=>{const dt=Date.now()-t0;if(dt>7000||(dt>(window.__spMin||1200)&&(window.gpsErr||window.gpsAfterIntro||(typeof last!=='undefined'&&last&&typeof vecData!=='undefined'&&vecData)||(provCam&&vecData)||noNet()))){clearInterval(tick);hide()}},150);")
rep('<span id="ver">wersja 555<','<span id="ver">wersja 556<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
