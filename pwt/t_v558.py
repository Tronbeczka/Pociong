# Wersja 558: legenda „Znaki na mapie” w ustawieniach – dział na liście (po „Wygląd i mapa”), ikony narysowane funkcjami mapy (kolory
# z mapy w pikselach), opisy, szukanie („legenda”, „ikony”), noc (tło ikon jak mapa nocą), „Wstecz” wraca do listy; mapa rysuje się
# jak dotąd (funkcje z opcjonalnym płótnem)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v558.html');VER=os.environ.get('VER','wersja 558')
PX="""(i)=>{const cv=[...document.querySelectorAll('#lgBody .lgRow canvas')][i];const c=cv.getContext('2d'),d=c.getImageData(0,0,cv.width,cv.height).data,out={};
  for(let k=0;k<d.length;k+=4){if(d[k+3]<200)continue;const h='#'+[d[k],d[k+1],d[k+2]].map(v=>v.toString(16).padStart(2,'0')).join('');out[h]=(out[h]||0)+1}return out}"""
def has(px,col,n=8):return px.get(col,0)>=n
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(500)
        rows=await pg.evaluate("()=>[...document.querySelectorAll('#setHome .setRow')].map(b=>[b.dataset.cat,b.querySelector('b').textContent,b.querySelector('small').textContent])")
        ks=[r[0] for r in rows]
        t('lista ustawień: „Znaki na mapie” zaraz po „Wygląd i mapa”',('legend' in ks) and ks.index('legend')==ks.index('look')+1 and rows[ks.index('legend')][1]=='Znaki na mapie',rows[:4])
        await pg.click('#setHome .setRow[data-cat=legend]');await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>({h:document.querySelector('#settings .sHead h2').textContent,vis:getComputedStyle(document.querySelector('#settings section[data-cat=legend]')).display,n:document.querySelectorAll('#lgBody .lgRow').length,hd:[...document.querySelectorAll('#lgBody .lgH')].map(e=>e.textContent),t:[...document.querySelectorAll('#lgBody .lgRow b')].map(e=>e.textContent),bg:getComputedStyle(document.querySelector('#lgBody .lgRow canvas')).backgroundColor,cw:document.querySelector('#lgBody .lgRow canvas').width})")
        exp=['Przejazd kolejowy','Przejazd bez zapór i świateł','Przejazd widoczny z daleka','Przejazd bez zapór – z daleka','Pociąg','Pociąg z karty u dołu ekranu','Fotoradar','Odcinkowy pomiar prędkości','Sygnalizacja świetlna','Znak STOP','Ustąp pierwszeństwa','Przejście dla pieszych','Próg zwalniający','Roboty drogowe na trasie','Zdarzenie drogowe na trasie','Policja','Wypadek','Roboty drogowe','Korek','Przeszkoda na drodze','Ślisko lub mgła','Parking','Stacja paliw','Ładowarka do aut elektrycznych','MOP – miejsce obsługi podróżnych','Bramki – punkt poboru opłat','Cel podróży','Przystanek po drodze','Start trasy','Trasa i korki']
        t('dział otwarty: tytuł „Znaki na mapie”, 6 grup, wszystkie pozycje (bez ukrytej „Awarii przejazdu”)',r['h']=='Znaki na mapie' and r['vis']!='none' and r['hd']==['Przejazdy kolejowe','Pociągi','Na drodze','Zgłoszenia kierowców','Przy trasie','Trasa'] and r['t']==exp,r)
        t('ikony w rozdzielczości ekranu (2×) na tle jak mapa (dzień: #ebe8df)',r['cw']==88 and r['bg']=='rgb(235, 232, 223)',(r['cw'],r['bg']))
        T_=lambda n:exp.index(n)
        px={n:await pg.evaluate(PX,T_(n)) for n in ['Przejazd kolejowy','Przejazd bez zapór i świateł','Przejazd widoczny z daleka','Przejazd bez zapór – z daleka','Pociąg','Pociąg z karty u dołu ekranu','Fotoradar','Odcinkowy pomiar prędkości','Policja','Znak STOP','Parking','Cel podróży','Przystanek po drodze','Trasa i korki']}
        t('przejazd: czerwona obwódka i kropka (#d32f2f), białe tło trójkąta, niebieskie „i”',has(px['Przejazd kolejowy'],'#d32f2f') and has(px['Przejazd kolejowy'],'#ffffff') and has(px['Przejazd kolejowy'],'#1a73e8') and not has(px['Przejazd kolejowy'],'#fff3a8',1),{k:v for k,v in px['Przejazd kolejowy'].items() if v>30})
        t('przejazd bez zapór i świateł: żółte tło trójkąta (#fff3a8)',has(px['Przejazd bez zapór i świateł'],'#fff3a8'),{k:v for k,v in px['Przejazd bez zapór i świateł'].items() if v>30})
        t('kropki z daleka: czerwona (#d32f2f) i bursztynowa (#f9a825)',has(px['Przejazd widoczny z daleka'],'#d32f2f') and has(px['Przejazd bez zapór – z daleka'],'#f9a825') and not has(px['Przejazd widoczny z daleka'],'#f9a825',1),(px['Przejazd widoczny z daleka'],px['Przejazd bez zapór – z daleka']))
        t('pociąg (rozkład, wygląd „kropka”): biała kropka z czarną obwódką; z karty – niebieska obwódka',has(px['Pociąg'],'#ffffff') and has(px['Pociąg'],'#000000') and has(px['Pociąg z karty u dołu ekranu'],'#1a73e8'),({k:v for k,v in px['Pociąg'].items() if v>30}))
        t('fotoradar czerwony (#c62828), odcinkowy pomiar pomarańczowy (#e65100), policja (#1a56db), STOP (#d32f2f), parking (#1a73e8)',
          has(px['Fotoradar'],'#c62828') and has(px['Odcinkowy pomiar prędkości'],'#e65100') and has(px['Policja'],'#1a56db') and has(px['Znak STOP'],'#d32f2f') and has(px['Parking'],'#1a73e8'),None)
        t('szpilki: cel czerwony (#d93025), przystanek fioletowy (#7c4dff)',has(px['Cel podróży'],'#d93025') and has(px['Przystanek po drodze'],'#7c4dff'),None)
        t('trasa i korki: kolor trasy i 4 kolory korków',all(has(px['Trasa i korki'],c,6) for c in ['#4285f4','#ffd600','#ff6d00','#e50000','#8a0000']),{k:v for k,v in px['Trasa i korki'].items() if v>20})
        await pg.screenshot(path='/tmp/shots/t558_dzien.png')
        await pg.evaluate("()=>{document.querySelector('#settings .sBody').scrollTop=2000}");await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/shots/t558_dzien_dol.png')
        # Wstecz → lista
        await pg.click('#setBack');await pg.wait_for_timeout(300)
        t('„Wstecz” – z powrotem do listy ustawień',await pg.evaluate("()=>$('setHome').style.display!=='none'&&$('settings').dataset.cat===''"))
        # szukanie
        res={}
        for q in ['legenda','ikony','oznaczenia']:
            await pg.fill('#sFind',q);await pg.wait_for_timeout(350)
            res[q]=await pg.evaluate("()=>[...document.querySelectorAll('#sFindRes .setRow b, #sFindRes button b')].map(e=>e.textContent)")
        await pg.fill('#sFind','');await pg.wait_for_timeout(200)
        t('szukanie: „legenda”, „ikony”, „oznaczenia” znajdują „Znaki na mapie”',all('Znaki na mapie' in v for v in res.values()),res)
        # wygląd pociągu
        await pg.evaluate("()=>{trainSkin='loco';setCat('legend')}");await pg.wait_for_timeout(300)
        pl=await pg.evaluate(PX,T_('Pociąg'))
        org=sum(v for k,v in pl.items() if int(k[1:3],16)>190 and 60<int(k[3:5],16)<150 and int(k[5:7],16)<110)
        t('wybrany wygląd pociągu (lokomotywa) – w legendzie taki sam (pomarańczowa lokomotywa jak na mapie)',org>150,(org,{k:v for k,v in pl.items() if v>30}))
        await pg.evaluate("()=>{trainSkin='classic'}")
        # noc
        await pg.evaluate("()=>{closeSettings();$('night').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{openSettings();setCat('legend')}");await pg.wait_for_timeout(500)
        nb=await pg.evaluate("()=>({n:document.body.classList.contains('night'),bg:getComputedStyle(document.querySelector('#lgBody .lgRow canvas')).backgroundColor,pal:PAL.night.bg})")
        pr=await pg.evaluate(PX,T_('Trasa i korki'))
        t('noc: tło ikon jak mapa nocą, trasa w nocnym kolorze',nb['n'] and nb['bg']=='rgb(20, 25, 38)' and has(pr,PALN:=(await pg.evaluate("()=>PAL.night.route")).lower(),6),(nb,PALN,{k:v for k,v in pr.items() if v>20}))
        await pg.screenshot(path='/tmp/shots/t558_noc.png')
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(300)
        # mapa rysuje się jak dotąd: znak przejazdu na nakładce mapy
        await pg.evaluate("()=>{$('night').click()}");await pg.wait_for_timeout(300)
        m=await pg.evaluate("""()=>{const o={p:{x:120,y:300,k:1},c:{nb:true},d:1e9};mx.clearRect(0,0,mk.width,mk.height);drawXMark(o,null);drawXDot({p:{x:200,y:300},c:{nb:false}},true);pin(260,300,1);startMark(300,300,1);
          const d=mx.getImageData(0,0,mk.width,mk.height).data;let y=0,r=0,pu=0;for(let k=0;k<d.length;k+=4){if(d[k]===255&&d[k+1]===243&&d[k+2]===168)y++;if(d[k]===211&&d[k+1]===47&&d[k+2]===47)r++;if(d[k]===217&&d[k+1]===48&&d[k+2]===37)pu++}return {y,r,pu}}""")
        t('mapa: funkcje bez płótna rysują na nakładce mapy jak dotąd',m['y']>50 and m['r']>50 and m['pu']>50,m)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
