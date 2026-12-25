#!/usr/bin/env python3
# Odchudzony rozkład jazdy dla aplikacji (pt_app.zip) z pełnego GTFS (polish_trains.zip, ok. 29 MB → ok. 6 MB).
# Aplikacja czyta z rozkładu tylko kilka plików i kolumn (buildGtfs w index.html), więc tutaj zostaje wyłącznie to, czego używa:
#  • kursy pociągów (route_type 2, 1xx, 4xx albo bez typu – jak filtr w aplikacji; autobusy zastępcze aplikacja i tak pomija),
#    tylko te, które jeżdżą w oknie dat [dziś − 2, dziś + 21] (czas polski): aplikacja liczy dziś, wczoraj i jutro, a bez internetu korzysta
#    z rozkładu sprzed najwyżej 6 dni – okno ma zapas także na ok. dwa tygodnie przerwy w aktualizacji (źródło nie odpowiada; plik
#    o tydzień dłuższym oknie jest większy tylko o ok. 3%);
#  • kolumny: calendar(_dates), routes (route_id, agency_id, route_short_name, route_long_name, route_type), trips (trip_id, route_id,
#    service_id, shape_id, trip_short_name, trip_headsign, plk_train_number), stops (stop_id, stop_lat, stop_lon – tylko używane przystanki),
#    stop_times (trip_id, stop_sequence, stop_id, arrival_time, departure_time);
#  • tory (shapes) tylko używane przez te kursy, w pliku shapes_d.txt: jeden tor w wierszu „shape_id;szer0,dł0,Δszer1,Δdł1,…” w jednostkach
#    0,000001° – bez strat (źródło ma najwyżej 6 miejsc po przecinku), więc aplikacja liczy z nich dokładnie to samo co z pełnego pliku;
#    liczby przyrostowe kompresują się kilka razy lepiej niż pełne współrzędne (tory to ok. 3/4 pełnego pliku).
# Użycie: gtfs_slim.py WEJ.zip WYJ.zip [RRRRMMDD]   |   gtfs_slim.py --check WYJ.zip  (sprawdzenie: wymagane pliki i niepuste dane)
import sys,io,csv,re,math,zipfile,datetime
NEED=('trips.txt','stop_times.txt','stops.txt','routes.txt')
def check(p):
    z=zipfile.ZipFile(p);n=set(z.namelist());bad=[x for x in NEED if x not in n]
    if bad:sys.exit('brak plików: '+', '.join(bad))
    cnt={x:z.read(x).count(b'\n')-1 for x in NEED}
    if min(cnt.values())<1:sys.exit('puste dane: '+str(cnt))
    print('pt_app.zip w porządku:',', '.join(f'{k} {v}' for k,v in cnt.items()),'| tory:','tak' if 'shapes_d.txt' in n else 'brak')
def mic(t):   # współrzędna jako liczba całkowita w 0,000001° – bez zaokrąglania przez liczby zmiennoprzecinkowe (dokładnie to, co w tekście)
    t=t.strip();m=re.fullmatch(r'(-?)(\d+)(?:\.(\d{0,6}))?',t)
    if not m:raise ValueError('współrzędna z więcej niż 6 miejscami po przecinku albo w złym formacie: '+t)
    v=int(m.group(2))*1000000+int((m.group(3) or '').ljust(6,'0'));return -v if m.group(1) else v
def slim(src,dst,D):
    LO=int((D-datetime.timedelta(days=2)).strftime('%Y%m%d'));HI=int((D+datetime.timedelta(days=21)).strftime('%Y%m%d'))
    z=zipfile.ZipFile(src);names=set(z.namelist());out={}
    def rd(n):
        f=io.TextIOWrapper(z.open(n),'utf-8-sig',newline='');r=csv.reader(f);h=[x.strip() for x in next(r)]
        return {k:i for i,k in enumerate(h)},r
    def wr(cols):
        b=io.StringIO();w=csv.writer(b,lineterminator='\n');w.writerow(cols);return b,w
    active=set()
    if 'calendar.txt' in names:
        ix,r=rd('calendar.txt');cols=[c for c in ['service_id','monday','tuesday','wednesday','thursday','friday','saturday','sunday','start_date','end_date'] if c in ix];b,w=wr(cols)
        for x in r:
            if not x or int(x[ix['end_date']])<LO or int(x[ix['start_date']])>HI:continue
            active.add(x[ix['service_id']]);w.writerow([x[ix[c]] for c in cols])
        out['calendar.txt']=b.getvalue()
    if 'calendar_dates.txt' in names:
        ix,r=rd('calendar_dates.txt');cols=['service_id','date','exception_type'];b,w=wr(cols)
        for x in r:
            if not x:continue
            d=int(x[ix['date']])
            if d<LO or d>HI:continue
            if x[ix['exception_type']]=='1':active.add(x[ix['service_id']])
            w.writerow([x[ix[c]] for c in cols])
        out['calendar_dates.txt']=b.getvalue()
    ix,r=rd('routes.txt');cols=[c for c in ['route_id','agency_id','route_short_name','route_long_name','route_type'] if c in ix];b,w=wr(cols);rtype={}
    for x in r:
        if not x:continue
        rtype[x[ix['route_id']]]=x[ix['route_type']] if 'route_type' in ix else '';w.writerow([x[ix[c]] for c in cols])
    out['routes.txt']=b.getvalue()
    rail=re.compile(r'^(2|1\d\d|4\d\d)$')
    ix,r=rd('trips.txt');cols=[c for c in ['trip_id','route_id','service_id','shape_id','trip_short_name','trip_headsign','plk_train_number'] if c in ix];b,w=wr(cols)
    trips=set();shp=set()
    for x in r:
        if not x or x[ix['service_id']] not in active:continue
        rt=rtype.get(x[ix['route_id']],'')
        if rt and not rail.match(rt):continue   # jak w aplikacji: autobusy i inne nie-pociągi pomijane
        trips.add(x[ix['trip_id']]);w.writerow([x[ix[c]] for c in cols])
        if 'shape_id' in ix and x[ix['shape_id']]:shp.add(x[ix['shape_id']])
    out['trips.txt']=b.getvalue()
    ix,r=rd('stop_times.txt');cols=['trip_id','stop_sequence','stop_id','arrival_time','departure_time'];b,w=wr(cols);stops=set()
    for x in r:
        if not x or x[ix['trip_id']] not in trips:continue
        stops.add(x[ix['stop_id']]);w.writerow([x[ix[c]] for c in cols])
    out['stop_times.txt']=b.getvalue()
    ix,r=rd('stops.txt');cols=['stop_id','stop_lat','stop_lon'];b,w=wr(cols)
    for x in r:
        if x and x[ix['stop_id']] in stops:w.writerow([x[ix[c]] for c in cols])
    out['stops.txt']=b.getvalue()
    if 'shapes.txt' in names and shp:
        ix,r=rd('shapes.txt');raw={}
        for x in r:
            if not x:continue
            s=x[ix['shape_id']]
            if s in shp:raw.setdefault(s,[]).append((float(x[ix['shape_pt_sequence']]),mic(x[ix['shape_pt_lat']]),mic(x[ix['shape_pt_lon']])))
        b=io.StringIO()
        for s,P in raw.items():
            P.sort(key=lambda p:p[0]);v=[];pa=po=0
            for q,a,o in P:v.append(a-pa);v.append(o-po);pa,po=a,o
            b.write(s+';'+','.join(map(str,v))+'\n')
        out['shapes_d.txt']=b.getvalue()
    zo=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=9)
    for n,t in out.items():zo.writestr(n,t)
    zo.close()
    import os
    print('okno dat',LO,'–',HI,'| kursów',len(trips),'| torów',len(shp),'| przystanków',len(stops),'| pt_app.zip',os.path.getsize(dst),'B')
if __name__=='__main__':
    if sys.argv[1]=='--check':check(sys.argv[2]);sys.exit(0)
    if len(sys.argv)>3:a=sys.argv[3];D=datetime.date(int(a[:4]),int(a[4:6]),int(a[6:8]))
    else:
        from zoneinfo import ZoneInfo
        D=datetime.datetime.now(ZoneInfo('Europe/Warsaw')).date()
    slim(sys.argv[1],sys.argv[2],D)
