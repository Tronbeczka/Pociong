# TomTom Routing API (calculateRoute) z lokalnego grafu testów (osrm.py): ta sama droga co w zastępczym OSRM, ale w formacie TomTom –
# odcinki (legs) między punktami pośrednimi, guidance.instructions z kodami manewrów TomTom (TURN_LEFT, ROUNDABOUT_RIGHT, MOTORWAY_EXIT_RIGHT,
# WAYPOINT_REACHED, ARRIVE_RIGHT…), numerami dróg, drogowskazami i kątem skrętu. Prawdziwi użytkownicy jeżdżą zwykle z TomTom (klucz domyślny),
# a testy dotąd prawie zawsze z OSRM (TomTom zablokowany) – ten zastępnik pozwala przejechać te same scenariusze ścieżką TomTom.
# sections – opcjonalnie odcinki korków (JAM / ROAD_CLOSURE) przez zmienną TT_JAM="od_m:do_m:poziom,…" (metry od startu trasy).
import re,json,os,sys
sys.path.insert(0,'/tmp/pwt')
import osrm as O
ANG={'straight':0,'slight right':30,'right':90,'sharp right':135,'slight left':-30,'left':-90,'sharp left':-135,'uturn':180}
def man(s,last_leg,first_leg):
    m=s['maneuver'];t=m['type'];md=m.get('modifier','')
    if t=='depart':return 'DEPART' if first_leg else None
    if t=='arrive':
        if not last_leg:return 'WAYPOINT_REACHED'
        return 'ARRIVE_LEFT' if 'left' in md else 'ARRIVE_RIGHT' if 'right' in md else 'ARRIVE'
    if t in('roundabout','rotary'):return 'ROUNDABOUT_BACK' if 'uturn' in md else 'ROUNDABOUT_LEFT' if 'left' in md else 'ROUNDABOUT_RIGHT' if 'right' in md else 'ROUNDABOUT_CROSS'
    if t in('exit roundabout','exit rotary','merge'):return None
    if t=='on ramp':return 'ENTER_MOTORWAY'
    if t=='off ramp':return 'MOTORWAY_EXIT_LEFT' if 'left' in md else 'MOTORWAY_EXIT_RIGHT'
    if t=='fork':return None if md in('','straight') else 'KEEP_LEFT' if 'left' in md else 'KEEP_RIGHT'
    if t in('turn','end of road','continue','new name'):
        if md=='straight':return 'STRAIGHT' if t in('turn','end of road') else None
        return {'left':'TURN_LEFT','right':'TURN_RIGHT','slight left':'BEAR_LEFT','slight right':'BEAR_RIGHT','sharp left':'SHARP_LEFT','sharp right':'SHARP_RIGHT','uturn':'MAKE_UTURN'}.get(md)
    return None
def tt(url):
    m=re.search(r'/calculateRoute/([^/]+)/json',url)
    pts=[tuple(map(float,x.split(','))) for x in m.group(1).split(':') if x]
    legs=[];ins=[];off=0.0;tsec=0.0;n=len(pts)-1;base=0
    for k,(a,b) in enumerate(zip(pts,pts[1:])):
        r=O.route([a,b])
        if not r:return {'routes':[]}
        j=O._rt(*r);co=j['geometry']['coordinates']
        legs.append({'summary':{'lengthInMeters':round(j['distance']),'travelTimeInSeconds':round(j['duration'])},'points':[{'latitude':c[1],'longitude':c[0]} for c in co]})
        so=0.0;st_t=0.0
        for s in j['legs'][0]['steps']:
            mm=man(s,k==n-1,k==0)
            if mm:
                md=s['maneuver'].get('modifier','')
                x={'maneuver':mm,'routeOffsetInMeters':round(off+so),'travelTimeInSeconds':round(tsec+st_t),'point':{'latitude':s['maneuver']['location'][1],'longitude':s['maneuver']['location'][0]},
                   'turnAngleInDecimalDegrees':ANG.get(md,0),'drivingSide':'RIGHT','instructionType':'TURN'}
                if s.get('name'):x['street']=s['name']
                if s.get('ref'):x['roadNumbers']=[q.strip() for q in s['ref'].split(';') if q.strip()]
                if s.get('destinations'):   # OSRM: „A4, 5: Jędrzychowice, Lubawka” – w TomTom numery dróg osobno, na drogowskazie same nazwy
                    dd=s['destinations']
                    if ':' in dd:
                        rf,dd=dd.split(':',1)
                        if 'roadNumbers' not in x:x['roadNumbers']=[q.strip() for q in rf.split(',') if q.strip()]
                    if dd.strip():x['signpostText']=dd.strip()
                if s['maneuver'].get('exit'):x['roundaboutExitNumber']=s['maneuver']['exit']
                ins.append(x)
            so+=s['distance'];st_t+=s['duration']
        off+=j['distance'];tsec+=j['duration'];base+=len(co)
    sec=[]
    for q in [x for x in os.environ.get('TT_JAM','').split(',') if x]:   # odcinki korków: od:do:poziom (metry od startu)
        a0,a1,lv=q.split(':');a0=float(a0);a1=float(a1);lv=int(lv)
        P=[p for L in legs for p in L['points']];cum=[0.0]
        for i in range(1,len(P)):cum.append(cum[-1]+O.dm(P[i-1]['latitude'],P[i-1]['longitude'],P[i]['latitude'],P[i]['longitude']))
        i0=next((i for i,c in enumerate(cum) if c>=a0),len(P)-1);i1=next((i for i,c in enumerate(cum) if c>=a1),len(P)-1)
        sec.append({'sectionType':'TRAFFIC','startPointIndex':i0,'endPointIndex':i1,'simpleCategory':'ROAD_CLOSURE' if lv>=4 else 'JAM','magnitudeOfDelay':min(3,lv),'effectiveSpeedInKmh':10,'delayInSeconds':60*lv})
    return {'formatVersion':'0.0.12','routes':[{'summary':{'lengthInMeters':round(off),'travelTimeInSeconds':round(tsec),'trafficDelayInSeconds':0,'trafficLengthInMeters':0},
            'legs':legs,'sections':sec,'guidance':{'instructions':ins,'instructionGroups':[]}}]}
async def handler(route,req):
    try:body=json.dumps(tt(req.url))
    except Exception as e:body=json.dumps({'routes':[]});print('ttstub błąd',e)
    await route.fulfill(status=200,content_type='application/json',body=body)
if __name__=='__main__':
    j=tt('https://api.tomtom.com/routing/1/calculateRoute/51.1079,17.0385:51.0300,16.7700/json?key=x')
    r=j['routes'][0];print(r['summary'],len(r['legs']),len(r['guidance']['instructions']))
    for x in r['guidance']['instructions'][:14]:print(' ',x['maneuver'],x['routeOffsetInMeters'],x.get('street',''),x.get('roadNumbers',''),x.get('signpostText',''),x.get('roundaboutExitNumber',''))
