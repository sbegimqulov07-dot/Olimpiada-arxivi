# Har xil yillar uchun umumiy ajratuvchi: tarjima md → out/asos_<kod>.json. Yil sozlamalari YIL lug'atida.
# Foydalanish: python3 asos2.py 25n
import json, os, re, sys
U = '/root/olimpiada/Olimpiada_arxivi_UZ/IChO'
RX_BET = re.compile(r'<!--\s*sahifa\s+(\d+)\s*-->')
# mas/yec: fayl; mm/ym: masala sarlavhasi regexi (1-guruh n, 2-guruh nom); mp/yp: punkt boshi regexi (1-guruh raqam)
# mp_n/yp_n: punkt raqamini masala raqami bilan to'ldirish (masalan "a" → "3.a"); malumot: (boshi, oxiri)
H = r'^## '
YIL = {}
exec(open('/home/claude/icho/skript/yillar.py', encoding='utf-8').read())
def bet(t, pos):
    b = RX_BET.findall(t[:pos]); return int(b[-1]) if b else None
def tozala(x):
    x = re.sub(r'^\|\s*\*{0,2}\d+%?\s*\*{0,2}\|.*ball.*\n(\|.*\n)*', '', x, flags=re.M | re.I)
    x = re.sub(r'\[Javob uchun joy\]', '', x)
    x = re.sub(r'^\s*(-{3,}|\*{3,})\s*$', '', x, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', x).strip()
def bolak(t, rx, stop=None):
    ms = list(re.finditer(rx, t, re.M)); out = {}
    for i, x in enumerate(ms):
        e = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        if stop:
            z = re.compile(stop, re.M).search(t, x.end(), e)
            if z: e = z.start()
        n = int(x.group(1))
        nom = (x.group(2) or '').strip() if x.lastindex and x.lastindex > 1 else ''
        a = out.get(n)
        out[n] = (a[0] if a else nom, (a[1] if a else '') + t[x.end():e], a[2] if a else x.start())
    return out
def punktlar(t, rx, n, tol):
    r = []
    for x in re.finditer(rx, t, re.M):
        raq = tol(n, x, t) if tol else x.group(1)
        if raq: r.append((x.start(), x.end(), raq))
    return r
def yasa(kod):
    c = YIL[kod]; yil = 2000 + int(kod[:2]) if int(kod[:2]) < 60 else 1900 + int(kod[:2])
    M = open(f"{U}/{yil}/{c['mas']}", encoding='utf-8').read()
    Y = open(f"{U}/{yil}/{c['yec']}", encoding='utf-8').read() if c.get('yec') else None
    if c.get('tuzat'): M, Y = c['tuzat'](M, Y)
    mas = bolak(M, c['mm'], c.get('mstop')); yec = bolak(Y, c['ym'], c.get('ystop')) if Y else {}
    out = []
    for n, (nom, mt, mpos) in sorted(mas.items()):
        if c.get('msil'): mt = c['msil'](n, mt)
        st = punktlar(mt, c['mp'], n, c.get('mtol'))
        yp = {}
        if n in yec:
            yt = yec[n][1]
            if c.get('ysil'): yt = c['ysil'](n, yt)
            ys = punktlar(yt, c.get('yp') or c['mp'], n, c.get('ytol') or c.get('mtol'))
            for i, (a, b, raq) in enumerate(ys):
                e = ys[i + 1][0] if i + 1 < len(ys) else len(yt)
                yp[raq] = (yp.get(raq, ('',))[0] + '\n\n' + yt[b if c.get('ybosh', True) else a:e], bet(Y[:yec[n][2]] + yt[:a], 10**9))
        kir = mt[:st[0][0]] if st else mt
        pp = []; kon = ''
        for i, (a, b, raq) in enumerate(st):
            e = st[i + 1][0] if i + 1 < len(st) else len(mt)
            tana = mt[b:e]
            j = tana.rfind('[Javob uchun joy]') if c.get('javobjoy') else -1
            if j >= 0:
                j0 = tana.find('[Javob uchun joy]')
                # javob joyidan keyingi matn (jadval qatori bo'lmasa) keyingi punkt kontekstiga o'tadi
                qe = tana.find('\n', j); qe = len(tana) if qe < 0 else qe
                sh, keyin = tana[:qe], tana[qe:]
            else: sh, keyin = tana, ''
            if c.get('ajrat'): sh, keyin = c['ajrat'](raq, sh, keyin)
            sh = c['shart'](sh) if c.get('shart') else sh
            ybt = yp.get(raq, ('', None))
            pp.append({'kod': kod + raq, 'raqam': raq, 'ball': 0, 'kontekst_md': tozala(kon), 'shart_md': tozala(sh),
                       'yechim_md': tozala(ybt[0]), 'asl_bet': {'masala': bet(M[:mpos] + mt[:a], 10**9), 'yechim': ybt[1]}})
            kon = keyin
        if tozala(kon) and pp: pp[-1]['shart_md'] += '\n\n' + tozala(kon)
        out.append({'n': n, 'kod': f'{kod}{n}', 'nom': c.get('nom', {}).get(n) or re.sub(r'\s*\(.*?ball.*?\)\s*$', '', nom).strip(' .—-:'),
                    'jami_ball': 0, 'ulush': c['ulush'].get(n), 'kirish_md': tozala(kir), 'punktlar': pp})
    mal = ''
    if c.get('malumot'):
        a, b = c['malumot']; i0 = re.search(a, M, re.M); i1 = re.compile(b, re.M).search(M, i0.end()) if i0 else None
        if i0 and i1: mal = re.sub(r'^#+ ', '### ', M[i0.start():i1.start()], flags=re.M)
    json.dump({'yil': yil, 'tur': 'nazariy', 'kod': kod, 'malumot_md': tozala(mal), 'masalalar': out},
              open(f'/home/claude/icho/out/asos_{kod}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for m in out:
        print(m['kod'], '|', m['nom'][:44], '|', len(m['punktlar']), ' '.join(p['raqam'] for p in m['punktlar']),
              '| yechimsiz:', ' '.join(p['raqam'] for p in m['punktlar'] if not p['yechim_md']) or '-')
if __name__ == '__main__': yasa(sys.argv[1])
