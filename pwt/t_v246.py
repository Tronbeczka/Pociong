# Wersja 246: panele – jednolite wiersze ustawień, wyniki wyszukiwania z ikoną, historia, wyzwania dnia, kolejność w planowaniu trasy.
# APP=/tmp/app/v246.html VER="wersja 246" python3 t_v246.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v246.html');VER=os.environ.get('VER','wersja 246')
PH={"features":[{"geometry":{"coordinates":[17.0320,51.1100]},"properties":{"name":"Rynek","city":"Wrocław","type":"street","osm_key":"highway"}}]}
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps(PH))
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,app=APP,routes=[('https://photon.komoot.io/**',photon)])
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        # ustawienia: żadna lista nie ma już opisu w opcjach; wiersz z opisem
        r=await pg.evaluate("""()=>{openSettings();const out={left:[],rows:{}};for(const s of document.querySelectorAll('#settings select')){const o=s.options[0];if(o&&/^[^:]{2,40}:\\s/.test(o.text))out.left.push(s.id+': '+o.text)}
          for(const id of ['zoomSel','theme','uiSize','sigDens','terrSel','det3Sel','sndmode','vsel','vmode','vbose','sndsel','offAuto']){const s=$(id),l=s&&s.closest('label');out.rows[id]=l?[l.className,(l.querySelector('span')||{}).textContent,s.options[s.selectedIndex].text]:null}return out}""")
        P('ustawienia',json.dumps(r,ensure_ascii=False))
        t('ustawienia: żadna lista nie ma opisu w treści opcji („Motyw: klasyczny”)',not r['left'],r['left'])
        ok=all(v and v[0]=='selRow' and v[1] for v in r['rows'].values()) and r['rows']['theme'][1]=='Motyw' and r['rows']['theme'][2]=='Klasyczny' and r['rows']['vsel'][1]=='Głos lektora' and r['rows']['vbose'][1]=='Długość komunikatów' and r['rows']['zoomSel'][2]=='Średnie'
        t('listy jako wiersze „opis … wartość” (Motyw … Klasyczny, Głos lektora, Długość komunikatów, Przybliżenie … Średnie)',ok,r['rows'])
        # wartości i działanie bez zmian
        r=await pg.evaluate("()=>{const s=$('zoomSel');s.value='2.1';s.onchange&&s.onchange();return {v:s.value,ls:localStorage.getItem('zoomPref'),txt:s.options[s.selectedIndex].text}}")
        t('zmiana wartości działa (przybliżenie „Duże” zapisane)',r['v']=='2.1' and r['ls']=='2.1' and r['txt']=='Duże',r)
        # lista głosów odbudowana – opis znów zdjęty
        r=await pg.evaluate("async()=>{fillVoices();await new Promise(r=>setTimeout(r,50));const s=$('vsel');return [...s.options].map(o=>o.text)}")
        t('lista głosów odbudowana przez aplikację – bez „Głos: ” w opcjach',r and not any(x.startswith('Głos:') for x in r),r)
        # wysokość wiersza listy (jedna linia opisu) – jak przełącznika
        r=await pg.evaluate("()=>{setCat('look');const h=e=>Math.round(e.getBoundingClientRect().height);return {theme:h($('theme').closest('label')),dim:h($('dimOn').closest('label')),map:h($('mapmode')),mapTxt:$('mapmode').textContent,val:($('mapmode').querySelector('.val')||{}).textContent}}")
        t('wiersz listy tak wysoki jak wiersz przełącznika (±6 px), „Mapa … Wektorowa”',abs(r['theme']-r['dim'])<=6 and r['theme']<=64 and r['val'] in ('Wektorowa','Kafelki'),r)
        await pg.evaluate("()=>{closeSettings()}")
        # wyszukiwanie: wynik z ikoną miejsca
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300);await pg.keyboard.type('Rynek');await pg.wait_for_timeout(1800)
        r=await pg.evaluate("()=>{const d=document.querySelector('#srchSug>div');if(!d)return null;const c=getComputedStyle(d,'::before');return {t:d.textContent,bg:c.backgroundImage.slice(0,30),w:c.width}}")
        t('wyszukiwanie: wynik z ikoną miejsca',r and 'svg' in r['bg'] and r['w']=='32px',r)
        await pg.evaluate("()=>{$('srchX').click()}")
        # wyzwania dnia: lista z paskiem postępu
        r=await pg.evaluate("()=>{openSettings();$('achOpen').click();const it=[...document.querySelectorAll('#achCh .chIt')];return {n:it.length,p:it.map(e=>e.querySelector('em').style.getPropertyValue('--p')),emoji:/[⬜✅]/.test($('achCh').textContent),wk:!!document.querySelector('#achCh details.chWk')}}")
        t('wyzwania dnia: wiersze z paskiem postępu, bez znaków ⬜/✅',r['n']>=1 and all(x!='' for x in r['p']) and not r['emoji'] and r['wk'],r)
        await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
        # historia: przyciski w okienku w stylu paneli
        r=await pg.evaluate("()=>{LSput('hist',[{t:Date.now()-3600000,from:'Dom',to:'Praca',km:12.4,min:24}]);$('hist').click();const b=[...$('histbox').querySelectorAll(':scope>button')].pop();const c=getComputedStyle(b);return {r:c.borderTopLeftRadius,h:Math.round(b.getBoundingClientRect().height),t:b.textContent}}")
        t('historia: przycisk „Zamknij” w stylu paneli (zaokrąglenie 14 px, ≥ 44 px)',r['r']=='14px' and r['h']>=44,r)
        await pg.evaluate("()=>{$('histbox').style.display='none'}")
        # planowanie: pola trasy przed wyborem auta
        r=await pg.evaluate("()=>{showPlanner();const pc=$('pickcars'),rt=$('rt'),pos=(a,b)=>!!(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING);return {inRt:rt.contains(pc),afterTo:pos($('to'),pc),afterMore:pos($('more'),pc),afterAlt:pos($('altlist'),pc),lbl:pc.previousElementSibling.textContent,cars:pc.children.length}}")
        t('planowanie trasy: najpierw pola trasy, opcje i podsumowanie, „Samochód na mapie” na końcu (auta nadal do wyboru)',r['inRt'] and r['afterTo'] and r['afterMore'] and r['afterAlt'] and r['lbl']=='Samochód na mapie' and r['cars']>=4,r)
        t('bez błędów',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
