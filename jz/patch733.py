# Wersja 733: jazda z przyczepą – limity zestawu także w Bośni i Hercegowinie, Serbii, Czarnogórze, Macedonii Północnej (80 poza zabudową, także na drogach
# ekspresowych i autostradach – ARBÖ, ADAC, ACV), Bułgarii (70 poza zabudową, 100 na autostradach; na drogach ekspresowych ostrożnie 70 – ACE, ADAC), Rumunii
# (80 poza zabudową, 90 na drogach ekspresowych, 120 na autostradach – ACE, ADAC), na Litwie (90 na drogach utwardzonych, także autostrady – Your Europe,
# ADAC, ACV), na Łotwie (80 poza zabudową, 90 na drogach ekspresowych – ACE, ACV, ADAC), w Szwecji (80 – ACE, Your Europe, ACV), Norwegii (80 – ACE, ARBÖ, ADAC), Finlandii (80 – ACE, ACV, fiński klub caravaningowy) i Belgii
# (zestaw do 3,5 t – jak samochód; cięższy – 90 na autostradach i ekspresowych – ACE, ACV) i Luksemburgu (75 poza zabudową, 90 na autostradach;
# ekspresowe ostrożnie 75 – visitluxembourg.com, ACL, ADAC, ACV);
# krótki opis do przypomnienia (s, sb) – gdy nie wynika z liczb (Belgia)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  NL:{a:[90,90,80],t:'80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach'}};   // 730: ADAC""",
    """  NL:{a:[90,90,80],t:'80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach'},   // 730: ADAC
  BA:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach'},   // Wersja 733: ARBÖ, ADAC, ACV
  RS:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach'},   // 733: ARBÖ, ADAC
  ME:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych'},   // 733: ARBÖ, ADAC
  MK:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach'},   // 733: ARBÖ, ADAC
  BG:{a:[100,70,70],t:'70 poza obszarem zabudowanym, 100 na autostradach'},   // 733: ACE, ADAC; drogi ekspresowe – ostrożnie 70
  RO:{a:[120,90,80],t:'80 poza obszarem zabudowanym, 90 na drogach ekspresowych, 120 na autostradach'},   // 733: ACE, ADAC
  LT:{a:[90,90,90],t:'90 poza obszarem zabudowanym na drogach utwardzonych (na innych 70), także na drogach ekspresowych i autostradach'},   // 733: Your Europe, ADAC, ACV
  LV:{a:[90,90,80],t:'80 poza obszarem zabudowanym, 90 na drogach ekspresowych'},   // 733: ACE, ACV, ADAC
  SE:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na autostradach'},   // 733: ACE, Your Europe, ACV
  NO:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na autostradach'},   // 733: ACE, ARBÖ, ADAC
  FI:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na autostradach'},   // 733: ACE, ACV, karavaanarit.fi
  LU:{a:[90,75,75],t:'75 poza obszarem zabudowanym, 90 na autostradach'},   // 733: visitluxembourg.com, ACL, ADAC, ACV; drogi ekspresowe – ostrożnie 75
  BE:{a:null,b:[90,90,90],sb:'90 na autostradach i drogach ekspresowych',t:'zestaw do 3,5 t – jak samochód; cięższy – 90 na autostradach i drogach ekspresowych'}};   // 733: ACE, ACV; b[2] = 90 – poza zabudową jak samochód (Flandria 70, Walonia 90)""")
rep("""function trlTx(k){const T=TRL_C[k];if(!T)return '';const A=(trlHv()&&T.b)||T.a;if(!A)return '';return""","""function trlTx(k){const T=TRL_C[k];if(!T)return '';const A=(trlHv()&&T.b)||T.a;if(!A)return '';if(A===T.b?T.sb:T.s)return A===T.b?T.sb:T.s;return""")   # 733: własny krótki opis (Belgia)
rep("""Limity zestawu aplikacja zna też w Niemczech, Czechach, na Słowacji, w Austrii, na Węgrzech, w Słowenii, Chorwacji, we Włoszech, w Szwajcarii, Francji, Danii i Holandii – w innych krajach znak z limitem dla samochodu jest szary.""","""Limity zestawu aplikacja zna w prawie wszystkich obsługiwanych krajach – poza Estonią, Grecją, Albanią i Kosowem, gdzie znak z limitem dla samochodu jest szary.""")
rep('<span id="ver">wersja 732<','<span id="ver">wersja 733<')
open(dst,'w').write(s);print('zapisano',dst)
