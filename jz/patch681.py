# Wersja 681: „wkrótce zamknięcie” – miejsce otwarte, które zamyka się w ciągu godziny (od teraz albo od chwili przyjazdu), ma stan godzin otwarcia
# na pomarańczowo (jak „Closes soon” w Mapach Google): listy „W pobliżu” i „Po drodze”, ulubione, ostatnie cele, wyniki wyszukiwania, pigułka w podglądzie
# miejsca i „Cel: …” w planerze; tekst i klasy bez zmian (data-soon), czytnik ekranu słyszy „zamknięcie za N min” w opisie pigułki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 679 ===== */\n",
    "/* ===== END Wersja 679 ===== */\n"
    "/* ===== Wersja 681: „wkrótce zamknięcie” – pomarańczowy ===== */\n"
    "#srchAlong .ls .t small .oh.on[data-soon],#srchFavs>div>span small.oh.on[data-soon],#srchRec>div>span small.oh.on[data-soon],#srchSug>div small.oh.on[data-soon],:is(body,body.night) #pick #sug>div small.oh.on[data-soon],#pick #ohinfo.on[data-soon]{color:#a15c00}\n"
    "body.night #srchAlong .ls .t small .oh.on[data-soon],body.night #srchFavs>div>span small.oh.on[data-soon],body.night #srchRec>div>span small.oh.on[data-soon],body.night #srchSug>div small.oh.on[data-soon],body.night #pick #sug>div small.oh.on[data-soon],body.night #pick #ohinfo.on[data-soon]{color:#f5b14c}\n"
    "#brwOh.on[data-soon]{background:#fdf0dc;color:#8a4b00}\n"
    "body.night #brwOh.on[data-soon]{background:#3a2c12;color:#f5c26b}\n"
    "/* ===== END Wersja 681 ===== */\n")
# ohLine – pole soon
rep("""  const t=ohTxt(st,ms,arr);if(t)return {t,c:st.open?'on':'off'};""",
    """  const t=ohTxt(st,ms,arr);if(t)return {t,c:st.open?'on':'off',soon:ohSoon(st,ms)};   // 681: soon – zamknięcie w ciągu godziny""")
rep("""function ohLine(s,ms,arr){""","""function ohSoon(st,ms){return !!(st&&st.open&&!st.all&&st.at!=null&&st.at>ms&&st.at-ms<=36e5)}   // Wersja 681: otwarte, ale zamknięcie w ciągu godziny
function ohLine(s,ms,arr){""")
# miejsca tworzenia napisu
rep("""  const sp=document.createElement('span');sp.className='oh '+L.c;sp.textContent=L.t;el.append(' · ',sp);return L.t;""",
    """  const sp=document.createElement('span');sp.className='oh '+L.c;sp.textContent=L.t;if(L.soon)sp.dataset.soon='1';el.append(' · ',sp);return L.t;   // 681""")
rep("""      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;b.after(m)}).catch(()=>{}));""",
    """      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;if(L.soon)m.dataset.soon='1';b.after(m)}).catch(()=>{}));""")
rep("""ft.className='ft';ft.textContent=f.title;m.className='oh '+L.c;m.textContent=L.t;sp.textContent='';sp.append(ft,m)}""",
    """ft.className='ft';ft.textContent=f.title;m.className='oh '+L.c;m.textContent=L.t;if(L.soon)m.dataset.soon='1';sp.textContent='';sp.append(ft,m)}""")
rep("""      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;tb.after(m)}).catch(()=>{});""",
    """      const m=document.createElement('small');m.className='oh '+L.c;m.textContent=L.t;if(L.soon)m.dataset.soon='1';tb.after(m)}).catch(()=>{});""")
# pigułka w podglądzie miejsca
rep("""      const T=t[0].toUpperCase()+t.slice(1);if(e.style.display==='flex'&&e.className.replace(/\\s*\\bcmp\\b/,'')===c&&e.textContent===T)return;   // 673: wersja skrócona to ten sam stan
      e.className=c;""","""      const T=t[0].toUpperCase()+t.slice(1),sn=c==='on'&&ohSoon(st,ms),mn=sn?Math.max(1,Math.ceil((st.at-ms)/6e4)):0;   // 681: wkrótce zamknięcie
      const AL=T+(sn?', zamknięcie za '+plN(mn,'minutę','minuty','minut'):'')+' – godziny otwarcia w całym tygodniu';   // 673: opis także w wersji skróconej (sama ikonka); 681: ile minut do zamknięcia
      if(e.style.display==='flex'&&e.className.replace(/\\s*\\bcmp\\b/,'')===c&&e.textContent===T&&(e.dataset.soon==='1')===sn){if(e.getAttribute('aria-label')!==AL)e.setAttribute('aria-label',AL);return}   // 673: wersja skrócona to ten sam stan; 681: minuty – tylko w opisie (bez przebudowy i bez ponownego odczytu)
      e.className=c;if(sn)e.dataset.soon='1';else delete e.dataset.soon;""")
rep("""      e.setAttribute('aria-label',T+' – godziny otwarcia w całym tygodniu');   // 673: także w wersji skróconej (sama ikonka)""",
    """      e.setAttribute('aria-label',AL);   // 673: także w wersji skróconej (sama ikonka); 681: z minutami do zamknięcia""")
# planer – „Cel: …”
rep("""  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';""",
    """  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';delete el.dataset.soon;   // 681""")
rep("""    el.className=hu?'unk':st.open?'on':'off';el.innerHTML=icoSvg('clock');""",
    """    el.className=hu?'unk':st.open?'on':'off';el.innerHTML=icoSvg('clock');if(!hu&&ohSoon(st,arr))el.dataset.soon='1';   // 681: zamknięcie w ciągu godziny od przyjazdu""")
rep('<span id="ver">wersja 680<','<span id="ver">wersja 681<')
open(dst,'w').write(s);print('zapisano',dst)
