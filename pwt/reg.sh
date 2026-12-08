#!/bin/bash
# regresja: bash reg.sh APP "wersja N" OUT [testy...]
APP=$1;VER=$2;OUT=$3;shift 3
TESTS=${@:-t_core t_junc t_hold t_plates t_gest t_v205 t_v206 t_v207 t_v208 t_v209 t_v210}
: > $OUT
cd /tmp/pwt
for t in $TESTS; do
  st=$(date +%s)
  APP=$APP VER="$VER" LINES=1 REF= timeout 1500 python3 $t.py > out/$t.log 2>&1
  r=$(grep -E "WYNIK" out/$t.log | tail -1); f=$(grep -c "^FAIL" out/$t.log); tb=$(grep -c "Traceback" out/$t.log)
  echo "$t $(( $(date +%s)-st ))s :: $r :: FAILS=$f TB=$tb" >> $OUT
done
echo ALLDONE >> $OUT
