# Wersja 237: komunikaty nie zasłaniają nagłówka ustawień, pole przekaźnika, czytelność przycisków nocą, przecinek dziesiętny,
# dzień według czasu lokalnego (także przy zmianie czasu), nazwy plików z godziną lokalną, panele otwierane z ustawień widoczne.
# APP=/tmp/app/v237.html VER="wersja 237" python3 t_v237.py
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v237.html');VER=os.environ.get('VER','wersja 237')
OVL="""()=>{const a=$('evToast').getBoundingClientRect(),h=document.querySelector('#achv.open .sHead')||document.querySelector('#settings.open .sHead'),b=h.getBoundingClientRect(),k=$('setBack').getBoundingClientRect();
  const hit=(p,q)=>p.left<q.right&&q.left<p.right&&p.top<q.bottom&&q.top<p.bottom;
  return {vis:getComputedStyle($('evToast')).display!=='none',top:Math.round(a.top),hb:Math.round(b.bottom),onHead:hit(a,b),onBack:hit(a,k)}}"""
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            nm='noc' if night else 'dzień'
            b,pg,logs=await launch(p,app=APP,night=night)
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
            if not night:t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            await pg.evaluate("()=>{OWNER=true;try{ownApply()}catch(e){}}")
            # 1) komunikat przy otwartych ustawieniach – pod nagłówkiem
            await pg.evaluate("()=>{openSettings();evToast('Skopiowano','Pomiar jest w schowku')}");await pg.wait_for_timeout(150)
            r=await pg.evaluate(OVL);P(nm,'ustawienia',r)
            t(f'{nm}: komunikat przy otwartych ustawieniach widoczny i pod nagłówkiem (nie zasłania tytułu ani „Wróć”) – od razu, bez czekania',r['vis'] and not r['onHead'] and not r['onBack'] and r['top']>=r['hb'],r)
            await pg.evaluate("()=>{setCat('diag');evToast('Skopiowano','Log jazdy w schowku')}");await pg.wait_for_timeout(500)
            r=await pg.evaluate(OVL)
            t(f'{nm}: także w kategorii ustawień',r['vis'] and not r['onHead'] and not r['onBack'],r)
            await pg.evaluate("()=>{setCat('');$('achOpen').click();evToast('🔒 Sportowy','Przejedź 100 km')}");await pg.wait_for_timeout(500)
            r=await pg.evaluate(OVL)
            t(f'{nm}: przy otwartych osiągnięciach komunikat pod ich nagłówkiem',r['vis'] and not r['onHead'] and r['top']>=r['hb'],r)
            await pg.evaluate("()=>{$('achBack').click();closeSettings();$('evToast').style.display='none'}")
            # podpowiedź z mapy (bez przycisków) znika przy otwarciu ustawień każdą drogą; z przyciskami zostaje, ale pod nagłówkiem
            await pg.evaluate("()=>{evToast('💡 Dotknij znaku przejazdu na mapie','Zobaczysz pociągi',[],9000)}");await pg.wait_for_timeout(100)
            m0=await pg.evaluate("()=>{const a=$('evToast').getBoundingClientRect(),tb=$('top').getBoundingClientRect().bottom,ns=$('nextStrip');return {top:Math.round(a.top),tb:Math.round(tb),strip:ns.style.display}}")
            await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(100)
            hid=await pg.evaluate("()=>getComputedStyle($('evToast')).display==='none'")
            t(f'{nm}: podpowiedź bez przycisków znika przy otwarciu ustawień (także wywołanym bez dotknięcia przycisku – np. z ekranu startu)',hid)
            await pg.evaluate("()=>{evToast('Nowa wersja','Odśwież, aby wczytać',[['Odśwież',()=>{}]],9000)}");await pg.wait_for_timeout(100)
            r=await pg.evaluate(OVL)
            t(f'{nm}: komunikat z przyciskiem w ustawieniach – widoczny, pod nagłówkiem',r['vis'] and not r['onHead'],r)
            await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(100)
            m1=await pg.evaluate("()=>{const a=$('evToast').getBoundingClientRect(),tb=$('top').getBoundingClientRect().bottom,ns=$('nextStrip');return {top:Math.round(a.top),tb:Math.round(tb),strip:ns.style.display,ns:Math.round(ns.getBoundingClientRect().bottom)}}")
            P(nm,'mapa',m0,m1)
            exp=m1['ns']+8 if m1['strip']=='flex' else m1['tb']+8
            t(f'{nm}: po zamknięciu ustawień komunikat wraca na swoje miejsce na mapie (pod górnym paskiem) od razu',abs(m1['top']-exp)<=2 or abs(m1['top']/1.0-exp*1.0)<=2,(m1,exp))
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
            # 2) pole przekaźnika
            await pg.evaluate("()=>{openSettings();setCat('diag')}");await pg.wait_for_timeout(300)
            f=await pg.evaluate("""()=>{const i=$('liveRelayIn'),l=i.closest('label'),cs=getComputedStyle(i),st=getComputedStyle($('settings'));
              const a=i.getBoundingClientRect(),b=l.getBoundingClientRect();const tx=document.createRange();tx.selectNodeContents(l.firstChild);const r=tx.getBoundingClientRect();
              return {bg:cs.backgroundColor,col:cs.color,setBg:st.getPropertyValue('--bg').trim(),w:Math.round(a.width),lw:Math.round(b.width),below:a.top>=r.bottom-1,rad:cs.borderRadius}}""")
            P(nm,'przekaźnik',f)
            t(f'{nm}: pole „Przekaźnik danych” na całą szerokość pod opisem, zaokrąglone',f['w']>=f['lw']-2 and f['below'] and f['rad']=='10px',f)
            if night:
                t('noc: pole przekaźnika ciemne (nie białe), jasny tekst',f['bg']!='rgb(255, 255, 255)' and sum(map(int,re.findall(r'\d+',f['bg'])[:3]))<150 and sum(map(int,re.findall(r'\d+',f['col'])[:3]))>500,f)
            # 3) przyciski z tłem akcentu
            await pg.evaluate("()=>setCat('adv')");await pg.wait_for_timeout(300)
            c=await pg.evaluate("()=>[getComputedStyle($('gload')).color,getComputedStyle($('gload')).backgroundColor,getComputedStyle($('save')).color]")
            await pg.evaluate("()=>{setCat('');$('achOpen').click()}");await pg.wait_for_timeout(400)
            c2=await pg.evaluate("()=>{const e=document.querySelector('.achTab.on');return e?[getComputedStyle(e).color,getComputedStyle(e).backgroundColor]:null}")
            P(nm,'przyciski',c,c2)
            def lum(s):
                v=[int(x)/255 for x in re.findall(r'\d+',s)[:3]];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];return .2126*v[0]+.7152*v[1]+.0722*v[2]
            def con(a,b):
                la,lb=lum(a),lum(b);return (max(la,lb)+.05)/(min(la,lb)+.05)
            t(f'{nm}: „Załaduj rozkład”, „Zapisz” i wybrana karta osiągnięć czytelne (kontrast napisu ≥ 4,5)',con(c[0],c[1])>=4.5 and con(c[2],c[1])>=4.5 and c2 and con(c2[0],c2[1])>=4.5,(c,c2,round(con(c[0],c[1]),1)))
            await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
            # 4) przecinek dziesiętny: historia, osiągnięcia
            if not night:
                h=await pg.evaluate("""()=>{LSput('hist',[{t:Date.now()-3600000,to:'Legnicka 12',km:6.2,min:17,est:15},{t:Date.now()-86400000,to:'Praca',km:12.4,min:24}]);$('hist').click();const s=$('histbox').innerText;$('histbox').style.display='none';return s}""")
                P('historia',h)
                t('historia: „6,2 km”, „12,4 km”, „(plan 15 min)”, bez „undefined” i bez kropki dziesiętnej',('6,2 km' in h) and ('12,4 km' in h) and ('(plan 15 min)' in h) and ('undefined' not in h) and not re.search(r'\d\.\d km',h),h)
                # 7) panele otwierane z ustawień są widoczne (nie leżą pod ustawieniami)
                for cat,i in (('data','hist'),('data','xstat'),('about','bbList')):
                    await pg.evaluate("(c)=>{$('histbox').style.display='none';openSettings();setCat(c)}",cat);await pg.wait_for_timeout(200)
                    await pg.evaluate("(i)=>$(i).click()",i);await pg.wait_for_timeout(700)
                    r=await pg.evaluate("()=>{const e=$('histbox');if(getComputedStyle(e).display==='none')return {vis:false};const q=e.getBoundingClientRect(),t=document.elementFromPoint(q.left+q.width/2,q.top+Math.min(40,q.height/2));return {vis:true,top:!!t&&e.contains(t),set:$('settings').classList.contains('open')}}")
                    t(f'„{i}” otwarte z ustawień: panel widoczny na wierzchu (nie pod ustawieniami)',r.get('vis') and r.get('top'),r)
                await pg.evaluate("()=>{$('histbox').style.display='none'}")
                a=await pg.evaluate("""()=>{const d=dKey(new Date());ACH_ST.d[d]=(ACH_ST.d[d]||0)+3.46;openSettings();$('achOpen').click();
                  const tabs=[...document.querySelectorAll('.achTab')];const st=tabs.find(x=>/Statyst/.test(x.textContent));if(st)st.click();
                  const s=$('achv').innerText;return {s:s.slice(0,1500),lk:lkTxt(12.34,20,' km'),ok:!!st}}""")
                P('osiągnięcia',a['lk'],a['s'][:400])
                t('osiągnięcia: postęp „12,3 / 20 km”; statystyki tygodnia i miesiąca z przecinkiem („3,5 km”)',a['lk']=='12,3 / 20 km' and a['ok'] and ('3,5 km' in a['s']) and not re.search(r'\d\.\d km',a['s']),a['lk'])
                await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
                # 6) nazwy plików
                fn=await pg.evaluate("""()=>{const out=[];const fd=window.fileDl;window.fileDl=(txt,name)=>out.push(name);
                  try{gpxDl({t0:Date.UTC(2026,11,10,8,5),t:Date.UTC(2026,11,10,8,5),pts:[[51.1,17.0,1765353900]],km:1})}catch(e){out.push('ERR '+e.message)}
                  window.fileDl=fd;return {gpx:out[0],li:locIso(Date.UTC(2026,6,1,22,30)),bb:bbFile({t:Date.UTC(2026,11,10,8,5)}).name}}""")
                P('pliki',fn)
                t('nazwy plików z godziną lokalną (GPX 09:05 zimą, zgłoszenie; 1 lipca 22:30 UTC = 2 lipca 00:30 czasu letniego)',fn['gpx']=='przejazd-2026-12-10-09-05.gpx' and fn['bb']=='przejazd-zgloszenie-2026-12-100905.json' and fn['li']=='2026-07-02T00:30',fn)
            t(f'{nm}: brak błędów aplikacji',await pg.evaluate("()=>errLog.length")==0 and not [l for l in logs if 'rror' in l],[l for l in logs if 'rror' in l][:3])
            await b.close()
        # 5) dzień lokalny – zegar ustawiony tuż po północy i przy zmianie czasu
        b,pg,logs=await launch(p,app=APP)
        await pg.clock.install(time='2026-12-10T23:30:00Z')   # 11 grudnia, 0:30 w Polsce
        await pg.reload();await pg.wait_for_timeout(2500)
        d=await pg.evaluate("()=>({d0:dayKey(),d1:dayKey(-1),m0:dKey(monday(0)),m1:dKey(monday(-1))})")
        P('0:30',d)
        t('0:30 czasu lokalnego (23:30 UTC): dzień osiągnięć to już nowy dzień, poprzedni to wczorajszy; tydzień od poniedziałku',d=={'d0':'2026-12-11','d1':'2026-12-10','m0':'2026-12-07','m1':'2026-11-30'},d)
        await pg.clock.set_system_time('2026-10-25T22:30:00Z')   # niedziela 25 października 23:30 – dzień zmiany czasu (25 godzin)
        d=await pg.evaluate("()=>({d0:dayKey(),d1:dayKey(-1),d2:dayKey(-2),m0:dKey(monday(0)),m1:dKey(monday(-1)),wk:(()=>{const o=[];for(let i=2;i>=0;i--){const dt=new Date(new Date().setHours(12,0,0,0)-i*86400000);o.push(dKey(dt))}return o})()})")
        P('zmiana czasu',d)
        t('dzień zmiany czasu (25 godzin), 23:30: dzień, wczoraj, przedwczoraj i tygodnie bez powtórzeń',d['d0']=='2026-10-25' and d['d1']=='2026-10-24' and d['d2']=='2026-10-23' and d['m0']=='2026-10-19' and d['m1']=='2026-10-12' and d['wk']==['2026-10-23','2026-10-24','2026-10-25'],d)
        await pg.clock.set_system_time('2026-03-29T22:30:00Z')   # poniedziałek 30 marca 0:30 czasu letniego (po dniu 23-godzinnym)
        d=await pg.evaluate("()=>({d0:dayKey(),d1:dayKey(-1),d2:dayKey(-2),m0:dKey(monday(0)),m1:dKey(monday(-1))})")
        P('czas letni',d)
        t('po przejściu na czas letni, 0:30: dzień, wczoraj, przedwczoraj i tygodnie poprawne',d=={'d0':'2026-03-30','d1':'2026-03-29','d2':'2026-03-28','m0':'2026-03-30','m1':'2026-03-23'},d)
        t('zegar testowy: brak błędów aplikacji',await pg.evaluate("()=>errLog.length")==0,await pg.evaluate("()=>errLog.slice(0,3)"))
        await b.close()
    t.end()
asyncio.run(main())
