# Wersja 683: e-winieta w czasie jazdy – lista „Przed nami”: „Płatna droga D1 · e-winieta – Czechy, Słowacja” (początek każdego odcinka z e-winietą
# przed autem); ok. 20 km wcześniej (albo od razu, gdy bliżej) jednorazowe przypomnienie na ekranie i krótko głosem; ta sama droga – nie częściej niż co 3 h
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(route.sct&&featOn('sctOn'))for(const x of route.sct)if(x.al>al+10&&!sctFut(x.z))out.push({k:'z',al:x.al,z:x.z});   // Wersja 612: wjazd do strefy czystego transportu""",
    """  if(route.sct&&featOn('sctOn'))for(const x of route.sct)if(x.al>al+10&&!sctFut(x.z))out.push({k:'z',al:x.al,z:x.z});   // Wersja 612: wjazd do strefy czystego transportu
  for(const v of slVig(route))out.push({k:'v',al:v.al,v});   // Wersja 683: płatna droga z e-winietą""")
rep("""    }else if(it.k==='z'){   // Wersja 612: wjazd do strefy czystego transportu
      I.className='slI z';I.innerHTML=icoSvg('leaf');""","""    }else if(it.k==='v'){   // Wersja 683: płatna droga z e-winietą
      I.className='slI toll';I.innerHTML=icoSvg('toll');
      const b=document.createElement('b');b.textContent='Płatna droga '+it.v.ref;T.append(b);
      const sm=document.createElement('small');sm.textContent=it.v.hu?'e‑winieta (e‑matrica) – Węgry':'e‑winieta – Czechy, Słowacja';T.append(sm);
    }else if(it.k==='z'){   // Wersja 612: wjazd do strefy czystego transportu
      I.className='slI z';I.innerHTML=icoSvg('leaf');""")
rep("""    else if(it.k==='z')x='strefa czystego transportu';   // Wersja 612""",
    """    else if(it.k==='z')x='strefa czystego transportu';   // Wersja 612
    else if(it.k==='v')x='płatna droga '+it.v.ref+', potrzebna e-winieta';   // Wersja 683""")
rep("""function vgNote(r){""","""function vigRef(s,la,lo){   // Wersja 683: płatny krok trasy na drodze z e-winietą → {ref, hu} albo null (M… – tylko w granicach Węgier)
  if(!s||!(s.tl>0)||!s.ref)return null;
  for(const f of String(s.ref).split(/\\s*[;,]\\s*/)){const g=f.replace(/\\s+/g,'').toUpperCase();
    if(/^[DR]\\d{1,2}$/.test(g))return {ref:g,hu:false};
    if(/^M\\d{1,2}$/.test(g)&&la>45.7&&la<48.6&&lo>16.1&&lo<22.9)return {ref:g,hu:true}}
  return null;
}
function slVig(R){   // Wersja 683: początki odcinków z e-winietą przed autem [{al, ref, hu}] (wyliczone raz na trasę)
  if(!R||!Array.isArray(R.steps)||!R.pts||!(R.len>0))return [];
  if(!R._vg){R._vg=[];let prev=null;
    for(const s of R.steps){if(!s||s.off==null)continue;let g=null;
      if(s.tl>0&&s.ref){const p=routeAt(R,Math.min(R.len,s.off+Math.min(s.dist||0,400)));g=vigRef(s,p[0],p[1])}
      if(g&&!(prev&&prev.ref===g.ref))R._vg.push({al:s.off,ref:g.ref,hu:g.hu});prev=g}}
  const al=R.along||0;return R._vg.filter(x=>x.al>al+10).slice(0,3);
}
function vgAhead(al){   // Wersja 683: ok. 20 km przed płatną drogą z e-winietą – przypomnienie (raz na trasę; ta sama droga – nie częściej niż co 3 h)
  const R=route;if(!R||!nav||window.preview||window.browse||R.vgSaid)return;
  const x=slVig(R)[0];if(!x)return;const d=x.al-al;if(d>20000)return;
  const k=x.ref+(x.hu?'H':'');if(vgAhead.k===k&&Date.now()-vgAhead.t<108e5){R.vgSaid=1;return}
  const on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};
  if(on('alarm')||on('wait')||$('dlg').classList.contains('open')||/\\bbad\\b/.test($('banner').className)||($('evToast').style.display==='block'&&$('evB').children.length))return;   // ważniejsze na ekranie – przy następnym odczycie
  R.vgSaid=1;vgAhead.k=k;vgAhead.t=Date.now();
  evToast('🎫 Płatna droga '+x.ref+' za '+fmtD(d),x.hu?'Na Węgrzech potrzebna jest e‑winieta (e‑matrica), kupiona przed wjazdem na autostradę.':'W Czechach i na Słowacji potrzebna jest e‑winieta, kupiona przed wjazdem na płatny odcinek (edalnice.cz, eznamka.sk).',null,10000);
  try{say('vig'+R.sid,'Za '+sayDist(d)+' płatna droga – potrzebna e-winieta.',[60],'Płatna droga '+x.ref+' za '+sayDist(d)+'.')}catch(e){}
  try{bbEv('vig',x.ref+' za '+Math.round(d)+' m')}catch(e){}
}
function vgNote(r){""")
rep("""  try{sctAhead(r.along)}catch(e){}   // Wersja 610: strefa czystego transportu przed nami""",
    """  try{sctAhead(r.along)}catch(e){}   // Wersja 610: strefa czystego transportu przed nami
  try{vgAhead(r.along)}catch(e){}   // Wersja 683: płatna droga z e-winietą przed nami""")
rep("['🌿','leaf','ok']];","['🌿','leaf','ok'],['🎫','toll','warn']];   /* 683: płatna droga z e-winietą */")
rep('<span id="ver">wersja 682<','<span id="ver">wersja 683<')
open(dst,'w').write(s);print('zapisano',dst)
