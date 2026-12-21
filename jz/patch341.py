# Wersja 341: „gdzie jest toaleta?” – najbliższy MOP na trasie (gdy są), inaczej stacja paliw (na trasie albo w pobliżu), z podpowiedzią
# „Toalety są zwykle na stacjach paliw i w miejscach obsługi podróżnych.” (dotąd „Nie rozumiem”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function jamVoice(){""","""async function wcVoice(){   // Wersja 341: toaleta – MOP na trasie, inaczej stacja paliw
  const pre='Toalety są zwykle na stacjach paliw i w miejscach obsługi podróżnych. ';
  if(route&&!window.preview&&!window.browse&&featOn('mopOn')&&pdList('mop').length)return pre+await pdVoice('mop');
  return pre+await pdVoice('fuel');
}
function jamVoice(){""")
rep("""    }else if(/(stacj\\w* (paliw|benzyn)|zatankowa|""","""    }else if(/(toalet|\\bwc\\b|łazienk|lazienk|ubikacj)/.test(t)){reply(await wcVoice())   // Wersja 341
    }else if(/(stacj\\w* (paliw|benzyn)|zatankowa|""")
rep('<span id="ver">wersja 340<','<span id="ver">wersja 341<')
open(dst,'w').write(s);print('zapisano',dst)
