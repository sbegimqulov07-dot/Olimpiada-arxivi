#!/bin/bash
# Yilni qayta qurish: asos (xarita bo'lsa asos3, aks holda asos2) → tekshiruv → sayt.  qur.sh <kod>
cd /home/claude/icho/skript; k=$1
if [ -f yil/$k.txt ]; then python3 asos3.py $k; else python3 asos2.py $k; fi > /tmp/a_$k.txt 2>&1; s=$?
if [ $s != 0 ]; then tail -4 /tmp/a_$k.txt; exit 1; fi
grep -E "XATO|ISHLATILMAGAN|QOLDIQ|yechimsiz: [^-]" /tmp/a_$k.txt | cut -c1-600
[ -f ../kalit/$k.py ] && python3 quril2.py $k /home/claude/kimyo-mock/icho
exit 0
