# Wersja 286: liczby w mowie zgodnie z polską gramatyką. Syntezator czyta cyfry w mianowniku: „około czterysta pięćdziesiąt metrów”,
# „ograniczenie do czterdzieści kilometrów”, „zjechać 2. zjazdem” → „drugi zjazdem”/„dwa zjazdem”. Teraz po „około”, „do”, „od”, „blisko”, „niespełna”
# (przed jednostką: metrów, kilometrów, minut, godzin…) liczba jest słownie w dopełniaczu („około czterystu pięćdziesięciu metrów”,
# „do stu czterdziestu kilometrów na godzinę”, „około jednej godziny i pięciu minut”), a numer zjazdu z ronda – liczebnikiem („drugim zjazdem”).
# Tylko to, co czyta syntezator – napisy na ekranie bez zmian. Nazwy jak „1 Maja” zostają (brak jednostki po liczbie).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function speak(text,vol,done){if(voiceMuted&&text!==undefined&&!speak.force){if(done)done();return}""",
    """// ---- Wersja 286: liczby w mowie w dopełniaczu i liczebniki porządkowe zjazdów z ronda ----
const PLG1=['zera','jednego','dwóch','trzech','czterech','pięciu','sześciu','siedmiu','ośmiu','dziewięciu','dziesięciu','jedenastu','dwunastu','trzynastu','czternastu','piętnastu','szesnastu','siedemnastu','osiemnastu','dziewiętnastu'];
const PLG10=['','','dwudziestu','trzydziestu','czterdziestu','pięćdziesięciu','sześćdziesięciu','siedemdziesięciu','osiemdziesięciu','dziewięćdziesięciu'];
const PLG100=['','stu','dwustu','trzystu','czterystu','pięciuset','sześciuset','siedmiuset','ośmiuset','dziewięciuset'];
const PL_ORD=['','pierwszym','drugim','trzecim','czwartym','piątym','szóstym','siódmym','ósmym','dziewiątym','dziesiątym'];
function plGen(n,fem){   // 0–9999 słownie w dopełniaczu: 450 – „czterystu pięćdziesięciu”; samo 1 – „jednego”/„jednej”, w liczbie złożonej – „jeden” (21 – „dwudziestu jeden”)
  n=Math.floor(n);if(!(n>=0&&n<10000))return String(n);
  if(n===1)return fem?'jednej':'jednego';
  const out=[],th=Math.floor(n/1000),h=Math.floor(n%1000/100),t=n%100;
  if(th)out.push(th===1?'tysiąca':PLG1[th]+' tysięcy');
  if(h)out.push(PLG100[h]);
  if(t){if(t<20)out.push(t===1?'jeden':PLG1[t]);else{out.push(PLG10[Math.floor(t/10)]);if(t%10)out.push(t%10===1?'jeden':PLG1[t%10])}}
  return out.join(' ')||'zera';
}
const PL_UNIT='metrów|metra|metry|kilometrów|kilometra|kilometry|minut|minuty|godzin|godziny|sekund|sekundy|procent';
const PL_RE=new RegExp('(^|[\\\\s(„])(około|do|od|blisko|niespełna)\\\\s+(\\\\d{1,4})(?![\\\\d,.:])\\\\s+('+PL_UNIT+')(?![a-ząćęłńóśźż])(\\\\s+i\\\\s+(\\\\d{1,4})(?![\\\\d,.:])\\\\s+('+PL_UNIT+')(?![a-ząćęłńóśźż]))?','gi');
function plSpeech(t){
  if(typeof t!=='string')return t;
  const fem=u=>/^(minuty|godziny|sekundy)$/i.test(u),one={minut:'minuty',godzin:'godziny',sekund:'sekundy','metrów':'metra','kilometrów':'kilometra'};
  const w=(n,u)=>{n=+n;if(n===1&&one[u.toLowerCase()])u=one[u.toLowerCase()];return plGen(n,fem(u))+' '+u};   // „około 1 minut” → „około jednej minuty”
  return t.replace(PL_RE,(m,b,p,n,u,x,n2,u2)=>b+p+' '+w(n,u)+(x?' i '+w(n2,u2):''))
    .replace(/(^|\\s)(\\d{1,2})\\. zjazdem/g,(m,b,n)=>b+(PL_ORD[+n]||n+'.')+' zjazdem');   // „2. zjazdem” → „drugim zjazdem”
}
function speak(text,vol,done){if(voiceMuted&&text!==undefined&&!speak.force){if(done)done();return}""")
rep("""    const u=new SpeechSynthesisUtterance(text),v=pickVoice();u.lang='pl-PL';""",
    """    const u=new SpeechSynthesisUtterance(plSpeech(text)),v=pickVoice();u.lang='pl-PL';   // Wersja 286: liczby słownie we właściwym przypadku""")
rep('<span id="ver">wersja 285<','<span id="ver">wersja 286<')
open(dst,'w').write(s);print('zapisano',dst)
