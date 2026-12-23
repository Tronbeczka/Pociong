# Wersja 439: ustawienia → „Historia i dane” – „Wyczyść historię przejazdów” (z liczbą zapisanych podróży, z potwierdzeniem); dotąd historii
# (cele, godziny, czasy jazdy) nie dało się usunąć bez czyszczenia danych przeglądarki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<button id="mpRec" class="sec" type="button">Wyczyść ostatnie cele<span class="val"></span></button>""","""<button id="mpRec" class="sec" type="button">Wyczyść ostatnie cele<span class="val"></span></button><button id="mpHist" class="sec" type="button">Wyczyść historię przejazdów<span class="val"></span></button>""")
rep("""  if(sc)['mpHome','mpWork','mpRec'].forEach(id=>sc.appendChild($(id)));   // na końcu działu""","""  if(sc)['mpHome','mpWork','mpRec','mpHist'].forEach(id=>sc.appendChild($(id)));   // na końcu działu (439: historia przejazdów)""")
rep("""    const n=(places.recent||[]).length;$('mpRec').querySelector('.val').textContent=n?String(n):'brak';
  };""","""    const n=(places.recent||[]).length;$('mpRec').querySelector('.val').textContent=n?String(n):'brak';
    {const h=LSget('hist',[]),k=Array.isArray(h)?h.length:0;$('mpHist').querySelector('.val').textContent=k?String(k):'brak'}   // Wersja 439
  };""")
rep("""    places.recent=[];savePlaces();try{renderChips()}catch(e){}try{renderRec()}catch(e){}upd();note('Wyczyszczono ostatnie cele');
  };""","""    places.recent=[];savePlaces();try{renderChips()}catch(e){}try{renderRec()}catch(e){}upd();note('Wyczyszczono ostatnie cele');
  };
  $('mpHist').onclick=async()=>{   // Wersja 439: historia przejazdów
    const h=LSget('hist',[]),n=Array.isArray(h)?h.length:0;if(!n){note('Historia przejazdów jest pusta');return}
    if(!await dlg({ic:'x',warn:true,title:'Wyczyścić historię przejazdów?',text:plF(n,'Zniknie','Znikną','Zniknie')+' '+plN(n,'zapisana podróż','zapisane podróże','zapisanych podróży')+' (cele, godziny, czasy jazdy). Ulubione miejsca i ostatnie cele zostaną.',ok:'Wyczyść',no:'Anuluj'}))return;
    LSput('hist',[]);try{const b=$('histbox');if(b&&b.style.display==='block')b.style.display='none'}catch(e){}upd();note('Wyczyszczono historię przejazdów');
  };""")
rep('<span id="ver">wersja 438<','<span id="ver">wersja 439<')
open(dst,'w').write(s);print('zapisano',dst)
