# Wersja 689: lista „Przed nami” – cel albo przystanek, który zamyka się w ciągu godziny od przyjazdu: „przyjazd ok. 19:35 · otwarte do 20:00”
# (na pomarańczowo, jak „wkrótce zamknięcie” z 681); zamknięty w chwili przyjazdu – jak dotąd „· zamknięte, gdy dojedziemy”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 685 ===== */\n",
    "/* ===== END Wersja 685 ===== */\n"
    "/* ===== Wersja 689: „Przed nami” – wkrótce zamknięcie celu ===== */\n"
    "#stepList .oh[data-soon]{color:#a15c00;font-weight:600}\n"
    "body.night #stepList .oh[data-soon]{color:#f5b14c}\n"
    "/* ===== END Wersja 689 ===== */\n")
rep("""if(st&&!st.open)S.textContent=tx+' · zamknięte, gdy dojedziemy'}).catch(()=>{})}""",
    """if(st&&!st.open)S.textContent=tx+' · zamknięte, gdy dojedziemy';
      else if(ohSoon(st,ea)){const t2=ohTxt(st,ea,1);if(t2){const sp=document.createElement('span');sp.className='oh on';sp.dataset.soon='1';sp.textContent=t2;S.append(' · ',sp)}}}).catch(()=>{})}   // Wersja 689: zamknięcie w ciągu godziny od przyjazdu""")
rep('<span id="ver">wersja 688<','<span id="ver">wersja 689<')
open(dst,'w').write(s);print('zapisano',dst)
