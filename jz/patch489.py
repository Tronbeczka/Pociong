# Wersja 489: komunikat o spóźnieniu (485) – ikona zegara w kolorze ostrzeżenia zamiast znaku ⏰ w tytule (jak inne komunikaty);
# godziny w treści bez łamania wiersza („cel 08:00” w jednym wierszu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("['📲','down','info'],['🕘','hist','info']];","['📲','down','info'],['🕘','hist','info'],['⏰','clock','warn']];   // 489: spóźnienie (przyjazd na godzinę)")
rep("try{evToast('⏰ Spóźnienie','Przyjazd ok. '+hm(eta)+' – '+late+' min po czasie (cel '+hm(g.t)+')',null,8000)}catch(e){}}",
    "try{evToast('⏰ Spóźnienie','Przyjazd ok.\\u00a0'+hm(eta)+' – '+late+'\\u00a0min po czasie (cel\\u00a0'+hm(g.t)+')',null,8000)}catch(e){}}   /* 489: godziny bez łamania wiersza */")
rep('<span id="ver">wersja 488<','<span id="ver">wersja 489<')
open(dst,'w').write(s);print('zapisano',dst)
