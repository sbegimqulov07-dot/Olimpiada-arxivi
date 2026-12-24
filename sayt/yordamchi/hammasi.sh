#!/bin/bash
# Ko'rsatilgan (yoki kaliti bor hamma) yillarni qayta qurish
cd /home/claude/icho/skript; L="$@"; [ -z "$L" ] && L=$(ls ../kalit | sed 's/\.py//' | grep n)
for k in $L; do ./qur.sh $k 2>&1 | grep -v "^muammolar: 0"; done
