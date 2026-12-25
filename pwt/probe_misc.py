import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=360,h=640,dpr=1,app='/tmp/app/v571.html',ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # 1) szukanie w ustawieniach ze znakami specjalnymi
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(300)
        for q in ['(','[',')\\\\','*+?','legenda (','.*','💥','zażółć gęślą jaźń']:
            await pg.fill('#sFind',q);await pg.wait_for_timeout(250)
        await pg.fill('#sFind','');await pg.evaluate("()=>{closeSettings()}")
        # 2) wyszukiwarka miejsc ze znakami specjalnymi (bez sieci do Photon – tylko lokalne podpowiedzi)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        for q in ['(','[ul.','\\\\','💥 test','a'*200]:
            await pg.fill('#srchIn',q);await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{$('srchX').click()}")
        # 3) ulubione z bardzo długą nazwą i emoji, ostatnie cele
        await pg.evaluate("""()=>{favs.push({title:'Bardzo długa nazwa ulubionego miejsca, która na pewno się nie mieści 🚂🚂🚂 Wrocław Główny peron 3',lat:51.1,lon:17.03});LSput('favs',favs);
          places.recent=[{label:'Ulica Bardzo Długiej Nazwy Która Się Nie Mieści 123/45, 50-001 Wrocław, dolnośląskie, Polska',lat:51.11,lon:17.02}].concat(places.recent||[]);savePlaces()}""")
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/shots/misc_srch.png')
        ov=await pg.evaluate("()=>{const B=$('srchBox').getBoundingClientRect();return [...$('srchBox').querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>B.right+1||r.left<B.left-1)}).map(e=>e.tagName+'.'+e.className).slice(0,8)}")
        print('wyszukiwarka – elementy poza ramką:',ov)
        await pg.evaluate("()=>{$('srchX').click();showPlanner();renderChips()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/shots/misc_plan.png')
        # 4) szybkie Jedź / X kilka razy
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        for _ in range(40):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):break
            await pg.wait_for_timeout(250)
        for i in range(4):
            await pg.evaluate("()=>{$('go').click()}");await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(300)
        st=await pg.evaluate("()=>({route:!!route,nav:!!nav,pick:$('pick').style.display,big:$('big').textContent})")
        print('po 4× Jedź/X:',st)
        err=[l for l in logs if 'pageerror' in l];print('błędy:',err[:5])
        await b.close()
asyncio.run(main())
