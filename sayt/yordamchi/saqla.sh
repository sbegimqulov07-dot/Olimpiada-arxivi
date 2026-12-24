#!/bin/bash
# Arxiv repo: tayyor (.done) qismlar, sayt skriptlari, kalit va tuzatmalar, kesma sozlamalari.  saqla.sh "<izoh>" [qo'shimcha yo'l ...]
set -e
T=$'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YGFGyszu3LwS2RDDFa7PFQ'
R=/home/claude/olimpiada-arxivi; cd $R; mkdir -p sayt; IZ="$1"; shift
for d in skript kalit tuzatma; do rm -rf sayt/$d; cp -r /home/claude/icho/$d sayt/; done; rm -rf sayt/skript/__pycache__
cp /home/claude/tarjimon_vazifa.md /home/claude/yechim_vazifa.md /home/claude/icho/HOLAT.md sayt/; mkdir -p sayt/yordamchi; cp /home/claude/{chiqar,saqla,hammasi,sinov_hammasi}.sh /home/claude/{sinov,korin,keng,sahifa}.cjs /home/claude/ustun.py /home/claude/kesim_hammasi.py sayt/yordamchi/
U=Olimpiada_arxivi_UZ/_ish; git add sayt $U/skript $U/kesim $U/navbat.json $U/fayllar.json Olimpiada_arxivi/IChO
for f in $U/holat/*.done; do i=$(basename $f .done); for x in $f $U/qismlar/$i.md $U/atamalar/$i.md $U/muammolar/$i.md; do [ -e $x ] && git add $x; done; done
for x in "$@"; do git add "$x"; done
git diff --cached --quiet || git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "$IZ$T"; git pull -q --rebase --autostash origin main 2>/dev/null || true; git push -q origin HEAD:main; git log --oneline -1; ls $U/holat | grep -c done
