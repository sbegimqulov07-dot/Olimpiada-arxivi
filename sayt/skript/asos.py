# IChO tarjima md fayllaridan punktlar asosini yasaydi (shart, kontekst, yechim) — Claude'siz, faqat tuzilma bo'yicha.
# Foydalanish: python3 asos.py 2026 nazariy  →  out/asos_26n.json
import json, os, re, sys

U = '/root/olimpiada/Olimpiada_arxivi_UZ/IChO'
yil, tur = sys.argv[1], sys.argv[2]
yy = yil[2:]
harf = {'nazariy': 'n', 'amaliy': 'a'}[tur]
d = f'{U}/{yil}'
mas = open(f'{d}/IChO{yil}_{tur}_masalalar_UZ.md', encoding='utf-8').read()
yec = open(f'{d}/IChO{yil}_{tur}_yechimlar_UZ.md', encoding='utf-8').read()

RX_MASALA = re.compile(r'^## T(\d+)\.\s*(.+)$', re.M)
RX_P_HEAD = re.compile(r'^### (\d+\.\d+)\s*\(([\d.]+)\s*ball\)\s*$', re.M)
RX_P_BOLD = re.compile(r'^\*\*(\d+\.\d+)\*\*\s*\(([\d.]+)\s*ball\)\s*(.*)$', re.M)
RX_BET = re.compile(r'<!--\s*sahifa\s+(\d+)\s*-->')


def bolaklar(t):
    """Masalalar bo'yicha: {n: (nom, matn)}"""
    m = list(RX_MASALA.finditer(t))
    out = {}
    for i, x in enumerate(m):
        oxir = m[i + 1].start() if i + 1 < len(m) else len(t)
        out[int(x.group(1))] = (x.group(2).strip(), t[x.end():oxir])
    return out


def oldingi_bet(t, pos, asl=None):
    b = [int(x.group(1)) for x in RX_BET.finditer(t[:pos])]
    return b[-1] if b else asl


def tozala(s):
    s = re.sub(r'^\|\s*\d+%\s*\|.*\n(\|.*\n)*', '', s, flags=re.M)  # masala boshidagi ballar jadvali
    s = re.sub(r'^\s*\[Javob uchun joy\]\s*$', '', s, flags=re.M)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()


# Ulushlar jadvali: | № | Nomi | ... | Jami ball | Ulushi (%) |
ulush = {}
_bb = mas[mas.find('Masalalar va baholash'):]
_bb = _bb[:_bb.find('\n\n', _bb.find('|'))]
for r in re.finditer(r'^\|\s*(\d+)\s*\|\s*([^|]+)\|\s*\d+\s*\|\s*\d+\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|', _bb, re.M):
    ulush[int(r.group(1))] = (int(r.group(3)), float(r.group(4)))

ym = bolaklar(yec)
masalalar = []
for n, (nom, matn) in bolaklar(mas).items():
    starts = []
    for x in RX_P_HEAD.finditer(matn):
        starts.append((x.start(), x.end(), x.group(1), float(x.group(2)), ''))
    for x in RX_P_BOLD.finditer(matn):
        starts.append((x.start(), x.end(), x.group(1), float(x.group(2)), x.group(3)))
    starts.sort()
    # yechimlar
    ytext = ym.get(n, ('', ''))[1]
    yh = list(re.finditer(r'^### (\d+\.\d+)[.\s]', ytext, re.M))
    yechim = {}
    for i, x in enumerate(yh):
        keyingi = re.compile(r'^#{2,3} ', re.M).search(ytext, x.end())
        oxir = keyingi.start() if keyingi else len(ytext)
        seg = ytext[x.start():oxir]
        seg = seg.split('\n', 1)[1] if '\n' in seg else ''
        yechim[x.group(1)] = (seg, oldingi_bet(ytext, x.start()))
    kirish = matn[:starts[0][0]] if starts else matn
    punktlar = []
    oxirgi = starts[0][0] if starts else 0
    for i, (s, e, raq, ball, qator) in enumerate(starts):
        nxt = starts[i + 1][0] if i + 1 < len(starts) else len(matn)
        tana = qator + '\n' + matn[e:nxt]
        j = tana.find('[Javob uchun joy]')
        shart, keyin = (tana[:j], tana[j:]) if j >= 0 else (tana, '')
        kontekst = matn[oxirgi:s] if i else ''
        # shart tugagan joy (matn ichida): keyingi punktgacha bo'lgan qolgan matn — keyingi punkt konteksti
        oxirgi = max(e, e + j - len(qator) - 1) if j >= 0 else nxt
        punktlar.append({
            'kod': f'{yy}{harf}{raq}', 'raqam': raq, 'ball': ball,
            'kontekst_md': tozala(kontekst), 'shart_md': tozala(shart),
            'yechim_md': tozala(yechim.get(raq, ('', None))[0]),
            'asl_bet': {'masala': oldingi_bet(matn, s), 'yechim': yechim.get(raq, ('', None))[1]},
        })
    jb, ul = ulush.get(n, (sum(p['ball'] for p in punktlar), None))
    masalalar.append({'n': n, 'kod': f'{yy}{harf}{n}', 'nom': nom, 'jami_ball': jb, 'ulush': ul,
                      'kirish_md': tozala(kirish), 'punktlar': punktlar})

os.makedirs('/home/claude/icho/out', exist_ok=True)
json.dump({'yil': int(yil), 'tur': tur, 'kod': f'{yy}{harf}', 'masalalar': masalalar},
          open(f'/home/claude/icho/out/asos_{yy}{harf}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for m in masalalar:
    s = sum(p['ball'] for p in m['punktlar'])
    print(m['kod'], m['nom'][:30], len(m['punktlar']), 'punkt', s, '/', m['jami_ball'], 'ball', m['ulush'], '%',
          'yechimsiz:', [p['raqam'] for p in m['punktlar'] if not p['yechim_md']])
