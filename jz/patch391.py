# Wersja 391: Ustawienia → Historia i dane – „Adres domu”, „Adres pracy” (zapisany adres po prawej; dotknięcie – usunięcie z potwierdzeniem,
# a bez adresu – podpowiedź, gdzie go zapisać) i „Wyczyść ostatnie cele” (liczba po prawej; ulubione zostają). Dotąd zapisanego domu ani pracy
# nie dało się usunąć, a ostatnich celów wyczyścić
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<button id="gpxRoute" class="sec" type="button">Eksportuj bieżącą trasę (GPX)</button></div></section>""",
"""<button id="gpxRoute" class="sec" type="button">Eksportuj bieżącą trasę (GPX)</button>
<button id="mpHome" class="sec" type="button">Adres domu<span class="val"></span></button>
<button id="mpWork" class="sec" type="button">Adres pracy<span class="val"></span></button>
<button id="mpRec" class="sec" type="button">Wyczyść ostatnie cele<span class="val"></span></button></div></section>""")
rep("""// ---- Wersja 348: przycisk „Wstecz” (Android, gest cofania) zamyka otwarte okno, zamiast zamykać aplikację ----""",
"""// ---- Wersja 391: moje miejsca w ustawieniach (Historia i dane) – usunięcie adresu domu / pracy, wyczyszczenie ostatnich celów ----
{
  const sc=document.querySelector('#settings .sc[data-g="data"]');
  if(sc)['mpHome','mpWork','mpRec'].forEach(id=>sc.appendChild($(id)));   // na końcu działu
  const short=l=>String(l||'').split(',')[0].trim().slice(0,28);
  const upd=()=>{
    $('mpHome').querySelector('.val').textContent=places.home?short(places.home.label):'nie zapisano';
    $('mpWork').querySelector('.val').textContent=places.work?short(places.work.label):'nie zapisano';
    const n=(places.recent||[]).length;$('mpRec').querySelector('.val').textContent=n?String(n):'brak';
  };
  upd();window.mpUpd=upd;
  new MutationObserver(upd).observe($('settings'),{attributes:true,attributeFilter:['class','data-cat']});
  const pl=(k,nm,btn)=>async()=>{
    const P=places[k];
    if(!P){note('Adres '+nm+' zapiszesz w planerze trasy','Wybierz cel i dotknij „Zapisz jako '+btn+'”.');return}
    if(!await dlg({ic:'x',warn:true,title:'Usunąć adres '+nm+'?',text:P.label,ok:'Usuń',no:'Anuluj'}))return;
    places[k]=null;savePlaces();try{renderChips()}catch(e){}upd();note('Usunięto adres '+nm);
  };
  $('mpHome').onclick=pl('home','domu','Dom');$('mpWork').onclick=pl('work','pracy','Praca');
  $('mpRec').onclick=async()=>{
    const n=(places.recent||[]).length;if(!n){note('Nie ma ostatnich celów');return}
    if(!await dlg({ic:'x',warn:true,title:'Wyczyścić ostatnie cele?',text:'Z wyszukiwarki i planera '+plF(n,'zniknie','znikną','zniknie')+' '+plN(n,'ostatni cel','ostatnie cele','ostatnich celów')+'. Ulubione miejsca, dom i praca zostaną.',ok:'Wyczyść',no:'Anuluj'}))return;
    places.recent=[];savePlaces();try{renderChips()}catch(e){}try{renderRec()}catch(e){}upd();note('Wyczyszczono ostatnie cele');
  };
}
// ---- Wersja 348: przycisk „Wstecz” (Android, gest cofania) zamyka otwarte okno, zamiast zamykać aplikację ----""")
rep('<span id="ver">wersja 390<','<span id="ver">wersja 391<')
open(dst,'w').write(s);print('zapisano',dst)
