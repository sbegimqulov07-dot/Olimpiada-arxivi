# Qator raqamlari xaritasi (yil/<kod>.txt) bo'yicha yilni punktlarga ajratish → out/asos_<kod>.json
# Xarita qatorlari (YORIQNOMA.md): FAYL m <nom.md> | FAYL y <nom.md> | MANBA <matn> | MALUMOT m:5-11 | M <n> | <nomi> | [ulush] · K m:12-30 · P <raqam> · C … · S … · Y …
import json, os, re, sys
sys.path.insert(0, '/home/claude/icho/skript')
import tozalash
from tuzat import tuzat_qol
RX_BET = re.compile(r'<!--\s*sahifa\s+(\d+)\s*-->')
def yasa(kod):
    yil = 2000 + int(kod[:2]) if int(kod[:2]) < 60 else 1900 + int(kod[:2]); ild = f'/root/olimpiada/Olimpiada_arxivi_UZ/IChO/{yil}'
    F = {}; nomi = {}; manba = ''; mal = ''; out = []; m = p = None; xato = []; ish = {}
    def ol(x, tur=''):
        r = []; b = None
        for q in x.split(','):
            g = re.fullmatch(r'\s*([a-z]):(\d+)(?:-(\d+))?\s*', q)
            if not g: xato.append('tushunarsiz oraliq: ' + q); continue
            L = F[g[1]]; i, j = int(g[2]), int(g[3] or g[2])
            if j > len(L) or i > j: xato.append(f'oraliq xato: {q} (fayl {len(L)} qator)'); continue
            r.append('\n'.join(L[i - 1:j])); s = RX_BET.findall('\n'.join(L[:i])); b = b or (int(s[-1]) if s else None)
            for k in range(i, j + 1): ish.setdefault((g[1], k), []).append(tur)
        return '\n\n'.join(r), b
    for no, q in enumerate(open(f'/home/claude/icho/skript/yil/{kod}.txt', encoding='utf-8'), 1):
        q = q.rstrip('\n')
        if not q.strip() or q.lstrip().startswith('#'): continue
        a, _, d = q.strip().partition(' '); d = d.strip()
        if a == 'FAYL': k, _, nm = d.partition(' '); nomi[k] = nm.strip(); F[k] = open(f'{ild}/{nm.strip()}', encoding='utf-8').read().split('\n')
        elif a == 'MANBA': manba = d
        elif a == 'MALUMOT': mal = ol(d, 'D')[0]
        elif a == 'M':
            z = [v.strip() for v in d.split('|')]; m = {'n': int(z[0]), 'kod': f'{kod}{z[0]}', 'nom': z[1], 'jami_ball': 0, 'ulush': float(z[2]) if len(z) > 2 and z[2] else None, 'kirish_md': '', 'ball_jadvallari': [], 'punktlar': []}; out.append(m)
        elif a == 'K': m['kirish_md'] = ol(d, 'K')[0]
        elif a == 'P': p = {'kod': kod + d, 'raqam': d, 'ball': 0, 'asl_ball': [], 'kontekst_md': '', 'shart_md': '', 'yechim_md': '', 'asl_bet': {'masala': None, 'yechim': None}}; m['punktlar'].append(p)
        elif a == 'C': p['kontekst_md'] = ol(d, 'C')[0]
        elif a == 'S': p['shart_md'], p['asl_bet']['masala'] = ol(d, 'S')
        elif a == 'Y': p['yechim_md'], p['asl_bet']['yechim'] = ol(d, 'Y')
        else: xato.append(f'{no}-qator tushunarsiz: {q}')
    RQ = r'^\s*(?:#+\s*)?(?:\*\*)?\(?(?:\d+[.-])?(?:\d+|[a-zA-Z]|[ivx]+)(?:[.-]\d+)*[).:]?(?:\*\*)?[).:]?\s+'
    for m in out:
        t = m['kirish_md']; m['ball_jadvallari'] = [b.strip() for b in tozalash.bloklar(t) if tozalash.ball_jadvali(b.strip())][:2]; m['kirish_md'] = tozalash.tozala(re.sub(r'^\s*##? [^\n]*\n', '', t), 'kirish')
        for p in m['punktlar']:
            s = p['shart_md']; p['asl_ball'] = re.findall(r'(\d+(?:[.,]\d+)?)\s*ball', s)[:6]
            if re.search(r"javob(?:lar)? varaqa|javob(?:lar)? varag'", s, re.I): p['varaqa'] = True
            s = re.sub(r'[ \t]*\*{0,2}\(\d+(?:[.,]\d+)? ball\)\*{0,2}\.?(?=\s|$)', '', s)
            s = re.sub(r'^\s*(?:<!--.*?-->\s*)*(?:#{2,4}\s*)?(?:\*\*)?\(?' + r'(?:\d+(?:[.-]\d+)*[a-z]?|[a-zA-Z]|[ivx]+)' + r'(?:\*\*)?[).:](?:\*\*)?\s+', '', s, count=1)
            p['shart_md'] = tozalash.varaqasiz(tozalash.tozala(s, 'shart'))[0]; p['kontekst_md'] = tozalash.tozala(p['kontekst_md'], 'kontekst')
            y = re.sub(r'^\s*(?:<!--.*?-->\s*)*(?:#{2,4}\s*)?(?:\*\*)?\(?' + r'(?:\d+(?:[.-]\d+)*[a-z]?|[a-zA-Z]|[ivx]+)' + r'(?:\*\*)?[).:](?:\*\*)?\s+', '', p['yechim_md'], count=1); p['yechim_md'] = tozalash.tozala(re.sub(r'^\s*\**\s*(?:YECHIM|Yechim)\s*:?\s*\**\s*$', '', y, flags=re.M))
    # hech qaysi bo'limga kirmagan matnli qatorlar
    for k, L in F.items():
        if k not in 'my': continue
        bosh = min([i for f, i in ish if f == k] or [1]); ox = max([i for f, i in ish if f == k] or [0]); qol = [i for i in range(bosh, ox + 1) if (k, i) not in ish and L[i - 1].strip() and not re.fullmatch(r'\s*(?:<!--.*?-->|#+ .*|-{3,}|\**YECHIM\**:?)\s*', L[i - 1])]
        if qol:
            g = []; 
            for i in qol:
                if g and i - g[-1][1] <= 2: g[-1][1] = i
                else: g.append([i, i])
            print(f'  ISHLATILMAGAN {k}:', ' '.join(f'{a}-{b}' if a != b else str(a) for a, b in g[:40]))
    tuzat_qol(kod, out, nomi['m'], nomi.get('y') or nomi['m'], ild)
    json.dump({'yil': yil, 'tur': 'nazariy', 'kod': kod, 'mas': nomi['m'], 'yec': nomi.get('y') or nomi['m'], 'manba': manba, 'malumot_md': tozalash.tozala(re.sub(r'^#+ ', '### ', mal, flags=re.M)), 'masalalar': out}, open(f'/home/claude/icho/out/asos_{kod}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for x in xato: print('  XARITA XATO:', x)
    for m in out: print(m['kod'], '|', m['nom'][:44], '|', len(m['punktlar']), ' '.join(p['raqam'] for p in m['punktlar']), '| yechimsiz:', ' '.join(p['raqam'] for p in m['punktlar'] if not p['yechim_md']) or '-')
if __name__ == '__main__': yasa(sys.argv[1])
