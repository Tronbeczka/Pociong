# Wersja 481: zaplanowany wyjazd – „wyjazd o 7:35 (5 min później) omija je wg rozkładu” i przycisk „Ustaw wyjazd na 7:35”;
# przy „Przyjazd na godzinę” – tylko wcześniejszy wyjazd (później = spóźnienie), bez przycisku; głosem „kiedy najlepiej wyjechać”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const h0=hit(0);R.fcHit=new Map(h0.map(o=>[o.r.x,o.d]));R.fcShift=null;",
    "const h0=hit(0);R.fcHit=new Map(h0.map(o=>[o.r.x,o.d]));R.fcShift=null;R.fcShiftAt=null;")
rep("if(inH(sh)&&!hit(sh).length){t+=' · wyjazd za ok. '+Math.round(sh/60)+' min omija je wg rozkładu';R.fcShift=sh;break}\n",
    """if(inH(sh)&&!hit(sh).length){t+=' · wyjazd za ok. '+Math.round(sh/60)+' min omija je wg rozkładu';R.fcShift=sh;break}
  if(when){   /* Wersja 481: zaplanowany wyjazd – najbliższa inna pora (wcześniej albo później), która omija pociągi; przy „Przyjazd na godzinę” tylko wcześniej
     (później to spóźnienie); nie bliżej niż za 6 min – bliższy wyjazd planer liczy jako „teraz” */
    const ar=!!(($('arrBy')||{}).value),S=ar?[-180,-300,-480,-600,-900]:[180,-180,300,-300,480,-480,600,-600,900,-900,1200,1800];
    for(const sh of S)if(dep+sh>=now+360&&inH(sh)&&!hit(sh).length){
      t+=' · wyjazd o '+new Date((dep+sh)*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' ('+Math.round(Math.abs(sh)/60)+' min '+(sh<0?'wcześniej':'później')+') omija je wg rozkładu';R.fcShiftAt=dep+sh;break}}
""")
rep("if(q&&!when&&R.fcShift>=480&&!(($('arrBy')||{}).value))fcGoBtn(box,R.fcShift)}).catch(()=>{});",
    "if(q&&!when&&R.fcShift>=480&&!(($('arrBy')||{}).value))fcGoBtn(box,R.fcShift);if(q&&when&&R.fcShiftAt&&!(($('arrBy')||{}).value))fcGoBtn(box,0,R.fcShiftAt)}).catch(()=>{});")
rep("""function fcGoBtn(box,sh){""","""function fcGoBtn(box,sh,abs){   /* Wersja 481: abs – godzina wyjazdu (s) przy zaplanowanym wyjeździe */""")
rep("  const at=new Date(Math.round((Date.now()+sh*1000)/60000)*60000),hm=at.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "  const at=new Date(Math.round((abs?abs*1000:Date.now()+sh*1000)/60000)*60000),hm=at.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});")
rep("(!dt&&R.fcShift?' Wyjazd za około '+Math.round(R.fcShift/60)+' minut je omija.':'')}",
    "(!dt&&R.fcShift?' Wyjazd za około '+Math.round(R.fcShift/60)+' minut je omija.':'')+(dt&&R.fcShiftAt?' Wyjazd o '+new Date(R.fcShiftAt*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' je omija.':'')}   // 481")
rep('<span id="ver">wersja 480<','<span id="ver">wersja 481<')
open(dst,'w').write(s);print('zapisano',dst)
