#!/bin/bash
# sprawdzenie wersji: składnia, ESLint (nowe błędy), komentarz „//” w środku linii (zakomentowany kod), zgodność ze starszym Safari
node /tmp/syncheck.js "$2" && bash /tmp/lint/lintcmp.sh "$1" "$2" && python3 /tmp/cmtcheck.py "$1" "$2" && python3 /tmp/compat.py "$1" "$2"
