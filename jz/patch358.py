# Wersja 358: ustawienia – „Wstecz” (strzałka w nagłówku i przycisk „Wstecz” na Androidzie) przy wpisanym wyszukiwaniu najpierw czyści
# wyszukiwanie i wraca do listy ustawień, a dopiero następne zamyka ustawienia (jak w ustawieniach Androida); z działu otwartego z wyników –
# z powrotem do wyników. Dotąd zamykało od razu, a po ponownym otwarciu wisiały stare wyniki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("$('setBack').onclick=()=>{if($('settings').dataset.cat)setCat('');else closeSettings()};",
    "$('setBack').onclick=()=>{const S=$('settings');if(S.dataset.cat)setCat('');else if(S.classList.contains('sFinding')&&window.setFind)window.setFind('');else closeSettings()};   // Wersja 358: najpierw czyści wyszukiwanie")
rep('<span id="ver">wersja 357<','<span id="ver">wersja 358<')
open(dst,'w').write(s);print('zapisano',dst)
