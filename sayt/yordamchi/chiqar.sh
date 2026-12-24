#!/bin/bash
# Nashr: sayt kodi va tayyor yillarni (kodlar) nashr papkasiga ko'chirib, GitHub'ga yuboradi.  chiqar.sh "<izoh>" [kod ...]
set -e
IZ="$1"; shift
W=/home/claude/kimyo-mock/icho; N=/home/claude/nashr/icho
for f in app.js app.css index.html tokens.css; do cp $W/$f $N/$f; done; mkdir -p $N/fonts $N/img $N/data; cp $W/fonts/* $N/fonts/
# brauzer eski kodni ushlab qolmasligi uchun versiya belgisi
v=$(cat $N/app.js $N/app.css $N/tokens.css | md5sum | cut -c1-8); sed -i -E "s#(app\.js|app\.css|tokens\.css)(\?v=[0-9a-f]+)?\"#\1?v=$v\"#g" $N/index.html
for k in "$@"; do python3 -c "import json;json.load(open('$W/data/$k.json'))"; cp $W/data/$k.json $N/data/$k.json; rm -rf $N/img/$k; cp -r $W/img/$k $N/img/$k; done
python3 - <<'P'
import glob, json, os, sys
sys.path.insert(0, '/home/claude/icho/skript')
from indeks import indeks_yoz
N = '/home/claude/nashr/icho'; os.path.exists(N + '/data/index.json') and os.remove(N + '/data/index.json')
for f in sorted(glob.glob(N + '/data/[0-9]*.json')): indeks_yoz(N, json.load(open(f, encoding='utf-8')))
i = json.load(open(N + '/data/index.json')); print(len(i), 'yil', sum(y['masala'] for y in i), 'masala', sum(y['punkt'] for y in i), 'punkt')
P
T=$'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YGFGyszu3LwS2RDDFa7PFQ'
cd /home/claude/nashr; git add icho; git diff --cached --quiet && { echo "o'zgarish yo'q"; exit 0; }
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$IZ$T"; git pull -q --rebase origin main; git push -q origin main; git log --oneline -1; du -sh icho | cut -f1
