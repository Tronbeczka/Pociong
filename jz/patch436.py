# Wersja 436: wyszukiwarka – „Dom” i „Praca” (gdy zapisane) na górze listy miejsc, z adresem; dotknięcie – podgląd miejsca z „Prowadź”
# (dotąd dom i praca były tylko w planerze trasy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 431 ===== */""","""/* ===== END Wersja 431 ===== */
/* ===== Wersja 436 ===== */
#srchFavs>div>span.plhome::before{background:var(--u-surf2) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231a73e8' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 11.2 12 4.5l8 6.7M6.5 9.4v10.1h11V9.4'/%3E%3Cpath d='M10 19.5v-5h4v5'/%3E%3C/svg%3E") center/18px 18px no-repeat}
#srchFavs>div>span.plwork::before{background:var(--u-surf2) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%231a73e8' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3.5' y='7.5' width='17' height='12' rx='2.5'/%3E%3Cpath d='M9 7.5v-2h6v2M3.5 12.5h17'/%3E%3C/svg%3E") center/18px 18px no-repeat}
body.night #srchFavs>div>span.plhome::before,body.night #srchFavs>div>span.plwork::before{filter:brightness(1.45)}
#srchFavs>div>span.plhome b,#srchFavs>div>span.plwork b,#srchFavs>div>span.plhome small,#srchFavs>div>span.plwork small{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#srchFavs>div>span.plhome b,#srchFavs>div>span.plwork b{font-weight:600}
#srchFavs>div>span.plhome small,#srchFavs>div>span.plwork small{font-weight:400;color:var(--u-ink2);font-size:.86rem;margin-top:1px}
/* ===== END Wersja 436 ===== */""")
rep("""    o();const P=LSget('park',null);if(!P)return;
    const b=$('srchFavs'),d=document.createElement('div'),sp=document.createElement('span');""","""    o();try{favPl()}catch(e){}const P=LSget('park',null);if(!P)return;   // Wersja 436: dom i praca (zaparkowane auto – nad nimi)
    const b=$('srchFavs'),d=document.createElement('div'),sp=document.createElement('span');""")
rep("""// wpis „Zaparkowane auto” na liście ulubionych""","""function favPl(){   // Wersja 436: „Dom” i „Praca” na górze listy miejsc w wyszukiwarce (gdy zapisane), z adresem
  const b=$('srchFavs');if(!b)return;
  for(const [k,nm] of [['work','Praca'],['home','Dom']]){const P=places[k];if(!P||!window.okPt(P))continue;
    const d=document.createElement('div'),sp=document.createElement('span');sp.className='pl'+k;sp.innerHTML='<b></b><small></small>';
    sp.querySelector('b').textContent=nm;sp.querySelector('small').textContent=P.label||'';
    sp.onclick=()=>{$('srchBox').style.display='none';placePick({title:nm,sub:P.label||'',label:P.label||nm,lat:+P.lat,lon:+P.lon})};
    d.appendChild(sp);b.insertBefore(d,b.firstChild)}
}
// wpis „Zaparkowane auto” na liście ulubionych""")
rep('<span id="ver">wersja 435<','<span id="ver">wersja 436<')
open(dst,'w').write(s);print('zapisano',dst)
