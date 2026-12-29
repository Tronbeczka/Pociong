# Wersja 663: okno „Godziny otwarcia” – przycisk „Zadzwoń: …”, gdy w OpenStreetMap jest numer telefonu (phone / contact:phone); przystanek dodany z podglądu
# w czasie jazdy niesie godziny otwarcia (jak z list „Po drodze”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 662 ===== */\n",
    "/* ===== END Wersja 662 ===== */\n"
    "/* ===== Wersja 663: okno godzin – „Zadzwoń” ===== */\n"
    "#dlg a.tel{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;margin:12px 0 0;padding:9px 14px;border-radius:14px;background:var(--u-surf2);color:var(--u-ink);\n"
    "  font-weight:700;font-size:.95rem;text-decoration:none;font-variant-numeric:tabular-nums}\n"
    "#dlg a.tel .ic{width:18px;height:18px;color:var(--u-acc)}\n"
    "#dlg a.tel:active{filter:brightness(.95)}\n"
    "/* ===== END Wersja 663 ===== */\n")
# numer telefonu z tagów
rep("function nbEl(e){const t=e.tags||{};return {id:e.id,",
r"""const OHX=new Map();   // Wersja 663: dodatkowe dane miejsc z OSM po numerze obiektu („N123” → {ph: telefon})
function telOf(t){   // pierwszy numer z phone / contact:phone / contact:mobile; '' – brak albo coś, co nie wygląda na numer
  const v=String((t&&(t.phone||t['contact:phone']||t['contact:mobile']))||'').split(/[;,]/)[0].trim(),d=v.replace(/\D/g,'');
  return d.length>=9&&d.length<=13&&/^\+?[\d\s()\-./]+$/.test(v)?v:'';
}
function ohxPut(k,t){const ph=telOf(t);if(!k)return;if(OHX.size>600)OHX.delete(OHX.keys().next().value);if(ph)OHX.set(k,{ph});else OHX.delete(k)}
function nbEl(e){const t=e.tags||{};ohxPut(osmId(e),t);return {id:e.id,""")
rep("    window._poiR=R;poi=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,",
    "    window._poiR=R;poi=(j.elements||[]).map(e=>{const t=e.tags||{};ohxPut(osmId(e),t);return {id:e.id,")   # 663
rep("  const p=fetchOverpass(q,9000).then(j=>{const e=((j&&j.elements)||[])[0];return (e&&e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null}).catch(()=>{OHF.delete(k);return null});",
    "  const p=fetchOverpass(q,9000).then(j=>{const e=((j&&j.elements)||[])[0];if(e)ohxPut(k,e.tags);return (e&&e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null}).catch(()=>{OHF.delete(k);return null});   // 663: telefon")
rep("    const P=fetchOverpass(q,12000).then(j=>{const m=new Map();for(const e of (j&&j.elements)||[]){const k=osmId(e);if(k)m.set(k,(e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null)}return m});",
    "    const P=fetchOverpass(q,12000).then(j=>{const m=new Map();for(const e of (j&&j.elements)||[]){const k=osmId(e);if(k){m.set(k,(e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null);ohxPut(k,e.tags)}}return m});   // 663: telefon")
# okno: przycisk „Zadzwoń”
rep("  const q=document.createElement('p');q.className='src';q.textContent='Godziny z OpenStreetMap – mogą być nieaktualne.';box.append(q);\n  dlg({ic:'clock',title:'Godziny otwarcia',text:nm,node:box,no:false,ok:'Zamknij'});",
    "  const x=it&&osmOk(it.osm)?OHX.get(it.osm):null,ph=x&&x.ph;   // Wersja 663: telefon z OSM\n"
    "  if(ph){const a=document.createElement('a');a.className='tel';a.href='tel:'+ph.replace(/[^\\d+]/g,'');a.innerHTML=icoSvg('phone');a.append('Zadzwoń: '+ph);box.append(a)}\n"
    "  const q=document.createElement('p');q.className='src';q.textContent='Godziny'+(ph?' i telefon':'')+' z OpenStreetMap – mogą być nieaktualne.';box.append(q);\n"
    "  dlg({ic:'clock',title:'Godziny otwarcia',text:nm,node:box,no:false,ok:'Zamknij'});")
# planer: cel i przystanek – numer obiektu do okna
rep("      el.onclick=()=>{try{ohWeekDlg(s,{title:String(pt.label||'').split(',')[0]},arr)}catch(e){}};",
    "      el.onclick=()=>{try{ohWeekDlg(s,{title:String(pt.label||'').split(',')[0],osm:pt.osm},arr)}catch(e){}};")
rep("    d.onclick=()=>{try{ohWeekDlg(s,{title:nm||'Przystanek'},ea)}catch(e){}};",
    "    d.onclick=()=>{try{ohWeekDlg(s,{title:nm||'Przystanek',osm:v.osm},ea)}catch(e){}};")
# przystanek z podglądu w czasie jazdy – z godzinami
rep("    ['Dodaj przystanek',()=>pdAddStop({lat:it.lat,lon:it.lon},lab)],",
    "    ['Dodaj przystanek',()=>pdAddStop({lat:it.lat,lon:it.lon,oh:it.oh,osm:it.osm},lab)],   // 663: z godzinami otwarcia")
rep('<span id="ver">wersja 662<','<span id="ver">wersja 663<')
open(dst,'w').write(s);print('zapisano',dst)
