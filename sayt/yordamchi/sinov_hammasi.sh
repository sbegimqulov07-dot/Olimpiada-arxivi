#!/bin/bash
# Kodlar bo'yicha brauzer testi: faqat muammoli qatorlar chiqadi
export NODE_PATH=/opt/node22/lib/node_modules; cd /home/claude
for k in "$@"; do n=$(python3 -c "import json;print(','.join(str(m['n']) for m in json.load(open('/home/claude/kimyo-mock/icho/data/$k.json'))['masalalar']))"); /opt/node22/bin/node sinov.cjs $k $n 2>&1 | grep -vE "^yillar" | grep -vE "buzuq rasm 0 \[\] kenglik 420 xom \[\]|^xatolar \[\]"; echo "$k OK"; done
