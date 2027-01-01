# Wersja 730: jazda z przyczepą – limity zestawu także w Szwajcarii (80 wszędzie poza zabudową; 100 tylko z dopuszczeniem), Francji (zestaw do 3,5 t – jak
# samochód, cięższy 80/90/90), Danii (80; 100 tylko z duńską plakietką; cięższy – 70 poza zabudową, na ekspresowych ostrożnie 70) i Holandii (80 poza
# zabudową, 90 na ekspresowych i autostradach) – ÖAMTC, ADAC, france.fr; TRL_C.a = null – jak samochód (bez ograniczenia znaku, przypomnienie jak bez przyczepy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  IT:{a:[80,70,70],t:'70 poza obszarem zabudowanym i na drogach ekspresowych, 80 na autostradach'}};""",
    """  IT:{a:[80,70,70],t:'70 poza obszarem zabudowanym i na drogach ekspresowych, 80 na autostradach'},
  CH:{a:[80,80,80],t:'80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach (100 tylko dla zestawu z takim dopuszczeniem)'},   // Wersja 730: ÖAMTC, ADAC
  FR:{a:null,b:[90,90,80],t:'zestaw do 3,5 t – jak samochód; cięższy – 80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach'},   // 730: ÖAMTC, france.fr; a: null – jak samochód
  DK:{a:[80,80,80],b:[80,70,70],t:'80 poza obszarem zabudowanym, także na autostradach (100 tylko z duńską plakietką po badaniu zestawu); zestaw cięższy niż 3,5 t – 70 poza obszarem zabudowanym, 80 na autostradach (na drogach ekspresowych źródła się różnią)'},   // 730: ADAC
  NL:{a:[90,90,80],t:'80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach'}};   // 730: ADAC""")
rep("""function trlCap(cc,c){const T=TRL_C[cc];if(!T)return null;const A=(trlHv()&&T.b)||T.a;return c==='mo'?A[0]:c==='ex'?A[1]:A[2]}""",
    """function trlCap(cc,c){const T=TRL_C[cc];if(!T)return null;const A=(trlHv()&&T.b)||T.a;if(!A)return null;return c==='mo'?A[0]:c==='ex'?A[1]:A[2]}   // 730: A = null – jak samochód""")
rep("""function trlTx(k){const T=TRL_C[k];if(!T)return '';const A=(trlHv()&&T.b)||T.a;return""","""function trlTx(k){const T=TRL_C[k];if(!T)return '';const A=(trlHv()&&T.b)||T.a;if(!A)return '';return""")
rep("""  return (trlOn()&&TRL_C[k]?'Limity z przyczepą: '+trlTx(k)+'.':""","""  return (trlOn()&&trlTx(k)?'Limity z przyczepą: '+trlTx(k)+'.':""")
rep("""const c=trlCap(tr,trlCls(spW,tr));if(v===0||(r!=null&&r>c))r=c}""","""const c=trlCap(tr,trlCls(spW,tr));if(c!=null&&(v===0||(r!=null&&r>c)))r=c}""")
rep("""      if(T){const t=d/(((trlHv()&&T.b)||T.a)[0]/3.6);if(t>du){add+=t-du;q.dur=t}}}""","""      const A=T&&((trlHv()&&T.b)||T.a);if(A){const t=d/(A[0]/3.6);if(t>du){add+=t-du;q.dur=t}}}   // 730: A = null – jak samochód""")
rep("""Limity zestawu aplikacja zna też w Niemczech, Czechach, na Słowacji, w Austrii, na Węgrzech, w Słowenii, Chorwacji i we Włoszech""",
    """Limity zestawu aplikacja zna też w Niemczech, Czechach, na Słowacji, w Austrii, na Węgrzech, w Słowenii, Chorwacji, we Włoszech, w Szwajcarii, Francji, Danii i Holandii""")
rep('<span id="ver">wersja 729<','<span id="ver">wersja 730<')
open(dst,'w').write(s);print('zapisano',dst)
