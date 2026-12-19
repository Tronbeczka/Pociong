# Wersja 286: liczby w mowie – po „około”, „do”… słownie w dopełniaczu; zjazd z ronda liczebnikiem („drugim zjazdem”); napisy bez zmian
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v286.html');VER=os.environ.get('VER','wersja 286')
CASES=[
 ('Za około 450 metrów ograniczenie prędkości do 40 kilometrów na godzinę.','Za około czterystu pięćdziesięciu metrów ograniczenie prędkości do czterdziestu kilometrów na godzinę.'),
 ('Proszę zwolnić. Obowiązuje ograniczenie do 140 kilometrów na godzinę.','Proszę zwolnić. Obowiązuje ograniczenie do stu czterdziestu kilometrów na godzinę.'),
 ('Do celu zostało 12,3 kilometra, około 1 godziny i 5 minut. Przyjazd o 14:32.','Do celu zostało 12,3 kilometra, około jednej godziny i pięciu minut. Przyjazd o 14:32.'),
 ('Do celu zostało 800 metrów, około 1 minuty. Przyjazd o 09:05.','Do celu zostało 800 metrów, około jednej minuty. Przyjazd o 09:05.'),
 ('Znalazłem szybszą trasę. Zaoszczędzimy około 21 minut.','Znalazłem szybszą trasę. Zaoszczędzimy około dwudziestu jeden minut.'),
 ('Dojechaliśmy na parking. Do celu jest około 300 metrów pieszo.','Dojechaliśmy na parking. Do celu jest około trzystu metrów pieszo.'),
 ('Zostało paliwa na około 40 kilometrów. Proszę zatankować.','Zostało paliwa na około czterdziestu kilometrów. Proszę zatankować.'),
 ('Za 300 metrów na rondzie proszę zjechać 2. zjazdem','Za 300 metrów na rondzie proszę zjechać drugim zjazdem'),
 ('Za 300 metrów proszę skręcić w lewo, a zaraz potem na rondzie zjechać 1. zjazdem','Za 300 metrów proszę skręcić w lewo, a zaraz potem na rondzie zjechać pierwszym zjazdem'),
 ('Prowadzę do 1 Maja','Prowadzę do 1 Maja'),
 ('Za 300 metrów proszę skręcić w prawo','Za 300 metrów proszę skręcić w prawo'),
 ('Proszę jechać autostradą A4 przez 16 kilometrów.','Proszę jechać autostradą A4 przez 16 kilometrów.'),
 ('Za około 1500 metrów stromy zjazd, 8 procent.','Za około tysiąca pięciuset metrów stromy zjazd, 8 procent.'),
 ('Zaoszczędzimy około 1 minut.','Zaoszczędzimy około jednej minuty.'),
 ('Do celu jest około 1 kilometrów.','Do celu jest około jednego kilometra.'),
]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        g=await pg.evaluate("()=>[[1,0],[1,1],[2,0],[21,0],[40,0],[101,0],[140,0],[450,0],[999,0],[1500,0],[2000,0],[5250,0]].map(([n,f])=>plGen(n,!!f))")
        exp=['jednego','jednej','dwóch','dwudziestu jeden','czterdziestu','stu jeden','stu czterdziestu','czterystu pięćdziesięciu','dziewięciuset dziewięćdziesięciu dziewięciu','tysiąca pięciuset','dwóch tysięcy','pięciu tysięcy dwustu pięćdziesięciu']
        t('liczebniki w dopełniaczu (1, 2, 21, 40, 101, 140, 450, 999, 1500, 2000, 5250)',g==exp,list(zip(g,exp)))
        r=await pg.evaluate("(c)=>c.map(x=>plSpeech(x[0]))",CASES)
        bad=[(c[0],x) for c,x in zip(CASES,r) if x!=c[1]]
        t('zdania: „około”/„do” + liczba w dopełniaczu, „i … minut”, zjazd z ronda; bez zmian: „1 Maja”, „Za 300 metrów”, „przez 16 kilometrów”, ułamki i godziny',not bad,bad)
        # syntezator dostaje słowa, a log/test – oryginał
        r=await pg.evaluate("""()=>{const U=window.SpeechSynthesisUtterance,got=[];window.SpeechSynthesisUtterance=function(x){got.push(x);return new U(x)};
          $('voice').checked=true;voiceMuted=false;speak.force=true;try{speak('Za 100 metrów na rondzie proszę zjechać 3. zjazdem',.5)}finally{speak.force=false;window.SpeechSynthesisUtterance=U}return got}""")
        t('syntezator: „…zjechać trzecim zjazdem”',r==['Za 100 metrów na rondzie proszę zjechać trzecim zjazdem'],r)
        tx=await pg.evaluate("()=>navStep({type:'roundabout',mod:'right',exit:3,name:'Legnicka',ref:'',dest:''},true).txt")
        t('napis na ekranie bez zmian: „Na rondzie zjedź 3. zjazdem”',tx.startswith('Na rondzie zjedź 3. zjazdem'),tx)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
