# 26n.json (qo'lda, fikrlash zanjirlari bilan tuzilgan) — yangi kesilgan rasmlar va qulay ko'rinishni qo'yish.
import glob, json, os, re, shutil, sys
sys.path.insert(0, '/home/claude/icho/skript')
from bezak import bezak, teg_uz
from indeks import indeks_yoz
C = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kimyo-mock/icho'
U = '/root/olimpiada/Olimpiada_arxivi_UZ/IChO/2026'
yoq = []
for f in glob.glob(f'{C}/img/26n/[my]_r*.png'):
    n = os.path.basename(f); p = 'yechimlar' if n[0] == 'y' else 'masalalar'; s = f'{U}/IChO2026_nazariy_{p}_UZ_rasmlar/{n[2:]}'
    if os.path.exists(s): shutil.copy(s, f)
    else: yoq.append(n)
d = json.load(open(f'{C}/data/26n.json'))
def yur(x):
    if isinstance(x, dict): return {k: (teg_uz(v) if k == 'teglar' else yur(v)) for k, v in x.items()}
    if isinstance(x, list): return [yur(v) for v in x]
    if isinstance(x, str) and '<' in x and '>' in x:
        x = re.sub(r'<(img[^>]*?) (?:width|height)="\d+"', r'<\1', x); x = re.sub(r'<(img[^>]*?) (?:width|height)="\d+"', r'<\1', x)
        return bezak(x, C)
    return x
d = yur(d)
for m in d['masalalar']:
    for p in m['punktlar']:
        for f in p['maydonlar']:
            if f['tur'] == 'tanlov' and max(len(re.sub(r'<[^>]+>', '', v)) for v in (f.get('variantlar_html') or f['variantlar'])) > 26: f['uzun'] = True
json.dump(d, open(f'{C}/data/26n.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
indeks_yoz(C, d); print('26n tayyor; yangi kesmasi topilmagan rasmlar:', yoq)
