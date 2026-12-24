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
_kod = sys.argv[1] if len(sys.argv) > 1 else ''
_yf = f'/home/claude/icho/skript/yil/{_kod}.py'   # yangi yillar: har yil sozlamasi alohida faylda
if os.path.exists(_yf): exec(open(_yf, encoding='utf-8').read())
sys.path.insert(0, '/home/claude/icho/skript')
import tozalash
from tuzat import tuzat_qol
def bet(t, pos):
    b = RX_BET.findall(t[:pos]); return int(b[-1]) if b else None
def tozala(x, qism=''): return tozalash.tozala(x, qism)
def bolak(t, rx, stop=None, c_nom=()):
    ms = list(re.finditer(rx, t, re.M)); out = {}
    for i, x in enumerate(ms):
        e = ms[i + 1].start() if i + 1 < len(ms) else len(t)
        if stop:
            z = re.compile(stop, re.M).search(t, x.end(), e)
            if z: e = z.start()
        n = int(x.group(1) or (x.group(2) if x.lastindex and x.lastindex > 1 else 0))
        gn = c_nom[0] if c_nom else 2
        nom = (x.group(gn) or '').strip() if x.lastindex and x.lastindex >= gn else ''
        a = out.get(n)
        out[n] = (a[0] if a else nom, (a[1] if a else '') + t[x.end():e], a[2] if a else x.start())
    return out
def punktlar(t, rx, n, tol):
    r = []
    for x in re.finditer(rx, t, re.M):
        raq = tol(n, x, t) if tol else x.group(1)
        if raq: r.append((x.start(), x.end(), raq))
    return r
def soz(x):
    x = re.sub(r'<!--.*?-->|!\[[^\]]*\]\([^)]*\)|[*_~^$\\{}|]', ' ', x, flags=re.S)
    return set(w.lower()[:6] for w in re.findall(r"[A-Za-z'‘’ʻ]{4,}|\d+(?:[.,]\d+)?", x))
RX_YECH = re.compile(r'^\s*(?:(?:\*\*|#+ |\*)?\s*(?:YECHIM|Yechim|yechim|JAVOB|Yechimi)\s*:?\s*(?:\*\*|\*)?\s*:?\s*\\?\s*$|\*\*\s*(?:YECHIM|Yechim|yechim|JAVOB|Yechimi)\s*:?\s*\*\*:?\s*)', re.M)
def yech_tozala(y, shart, keyingi, kon=''):
    # 1) takrorlangan savolni tashlash: YECHIM belgisidan keyingi qism; 2) keyingi punkt kontekstidan boshlab kesish
    y = re.sub(r'^\s*\*?\(\d+(?:\.\d+)? ball\)\*?\s*', '', y)
    ms = list(RX_YECH.finditer(y))
    if ms:
        old = y[:ms[0].start()]; y = y[ms[0].end():]; y = RX_YECH.sub('', y)
        if 'rasmlar/' in old and 'rasmlar/' not in shart and 'rasmlar/' not in kon:
            y = '\n\n'.join(q for q in re.split(r'\n\s*\n', old) if re.match(r'\s*(!\[|\*Rasm)', q)) + '\n\n' + y
    qs = re.split(r'(\n\s*\n)', y.lstrip('\n')); a = soz(re.split(r'\n\s*\n', shart)[0]); w = soz(qs[0])
    if len(qs) > 2 and len(a) >= 4 and len(w) >= 4 and len(a & w) >= 0.45 * min(len(a), len(w)) and len(w) < 3 * len(a): y = ''.join(qs[2:])
    qs = re.split(r'(\n\s*\n)', y); jadvalsiz = lambda x: re.sub(r'^\s*\|.*$', '', x, flags=re.M)
    # 2) «Jami: N ball» bo'lsa: undan keyin faqat baholash izohlari (ichida «ball» bor) qoladi, qolgani — keyingi punkt konteksti
    jam = [i for i in range(0, len(qs), 2) if re.search(r'\bJami\b[^\n]{0,25}\d(?:[.,]\d+)?\s*ball', re.sub(r'[*_]', '', jadvalsiz(qs[i])))]
    if jam and _kod in ('19n', '18n', '15n'):
        i = jam[-1] + 2
        while i < len(qs) and re.search(r'\bball', jadvalsiz(qs[i])) and not re.match(r'\s*#', qs[i]): i += 2
        return ''.join(qs[:i - 1])
    # 3) aks holda keyingi punkt kontekstiga o'xshash xatboshidan kesish — lekin undan keyin baholash («N ball») qolsa, kesilmaydi
    if keyingi:
        ks = [soz(q) for q in re.split(r'\n\s*\n', keyingi) if not re.match(r'\s*(\*Rasm|!\[|\*?\[?Tarjimon)', q)]; ks = [q for q in ks if len(q) >= 5]
        u = 0
        for i in range(0, len(qs), 2):
            w = soz(qs[i])
            if i and len(w) >= 5 and not re.match(r'\s*(\*Rasm|!\[|\*?Baholash)', qs[i]) and any(len(w & k) >= 0.5 * min(len(w), len(k)) and len(w & k) >= 0.3 * max(len(w), len(k)) for k in ks) and (_kod in ('24n', '22n', '21n') or not re.search(r'\d\s*ball\b', jadvalsiz(''.join(qs[i:])))): return y[:u]
            u += len(qs[i]) + (len(qs[i + 1]) if i + 1 < len(qs) else 0)
    return y
RX_ILOVA = re.compile(r'^\s*(?:[-*•□☐] |\*?\(?(?:[a-zA-Z]|[ivx]+|\d+)[).]\s|\*\*\(?[a-zA-Z0-9]{1,3}[).:]\*\*|\*\*[a-zA-Z0-9]{1,3}\*\*\s*[:=—–-]|\||\*?\*?(?:Agar|Ko.rsatma|Eslatma|Maslahat|Izoh|Hint)|\$\$|□|☐|\[Javob)')
def shart_ajrat(sh):
    # savol = birinchi xatboshi + variantlar/izohlar; qolgani keyingi punkt konteksti
    sh = re.sub(r'^\s*\*?\((?:\d+(?:[.,]\d+)?) ball\)\.?\*?\s*', '', sh)
    qs = re.split(r'(\n\s*\n)', sh.lstrip('\n')); u = len(qs[0]); i = 2
    while i < len(qs):
        q = re.sub(r'<!--.*?-->', '', qs[i], flags=re.S).strip()
        if q and not RX_ILOVA.match(q): break
        u += len(qs[i - 1]) + len(qs[i]); i += 2
    z = sh.lstrip('\n'); return z[:u], z[u:]
def davom_kochir(pp):
    """Kontekst boshidagi oldingi savolning davomini (gap qoldig'i, □ variantlar) o'z savoliga qaytaradi."""
    for p, q in zip(pp, pp[1:]):
        bl = tozalash.bloklar(q['kontekst_md']); oldin = p['shart_md']
        while bl:
            t = tozalash.RX_IZOH.sub('', bl[0]).strip(); qat = [z for z in t.split('\n') if z.strip()]
            katak = qat and all(re.match(r'\s*(?:[-*]\s+)?[□☐☒]', z) for z in qat)
            davom = re.match(r"(?:ekan|va |hamda |ko'rinish|bo'lsa\b|deb |orqali |yoki |ifoda)", t) or (t[:1].islower() and oldin.rstrip().endswith('$$'))
            if not t: del bl[0]
            elif katak and len(re.findall(r'[□☐]', oldin)) < 2: oldin += '\n\n' + bl.pop(0)
            elif katak and len(qat) > 1: del bl[0]
            elif davom and not katak: oldin += '\n\n' + bl.pop(0)
            else: break
        if oldin != p['shart_md'] or len(bl) != len(tozalash.bloklar(q['kontekst_md'])):
            p['shart_md'] = oldin; q['kontekst_md'] = tozala('\n\n'.join(bl), 'kontekst')
def yasa(kod):
    c = YIL[kod]; yil = 2000 + int(kod[:2]) if int(kod[:2]) < 60 else 1900 + int(kod[:2])
    M = open(f"{U}/{yil}/{c['mas']}", encoding='utf-8').read()
    Y = open(f"{U}/{yil}/{c['yec']}", encoding='utf-8').read() if c.get('yec') else None
    if c.get('tuzat'): M, Y = c['tuzat'](M, Y)
    mas = bolak(M, c['mm'], c.get('mstop'), (c['bolaknom'],) if c.get('bolaknom') else ()); yec = bolak(Y, c['ym'], c.get('ystop'), (c['bolaknom'],) if c.get('bolaknom') else ()) if Y else {}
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
            yech1 = None
            if c.get('bir'):
                sh, yech1, keyin2 = c['bir'](raq, tana)
                if keyin2: keyin = (keyin2 + '\n\n' + keyin).strip()
            if c.get('qisqa') and not c.get('bir'):
                sh, k2 = shart_ajrat(sh); keyin = (k2 + '\n\n' + keyin).strip()   # javob joyidan keyingi matn yo'qolmasin
            if c.get('ajrat'): sh, keyin = c['ajrat'](raq, sh, keyin)
            varaqa = bool(re.search(r"javob(?:lar)? varaqa|javob(?:lar)? varag'", sh, re.I))
            asl = re.findall(r'(\d+(?:[.,]\d+)?)\s*ball', sh)
            sh = c['shart'](sh) if c.get('shart') else sh
            sh = re.sub(r'[ \t]*\*{0,2}\(\d+(?:[.,]\d+)? ball\)\*{0,2}\.?(?=\s|$)', '', sh)
            ybt = (yech1, bet(M[:mpos] + mt[:a], 10**9)) if yech1 is not None else yp.get(raq, ('', None))
            pp.append({'kod': kod + raq, 'raqam': raq, 'ball': 0, 'asl_ball': asl[:6], 'kontekst_md': tozala(kon, 'kontekst'), 'shart_md': tozalash.varaqasiz(tozala(sh, 'shart'))[0], **({'varaqa': True} if varaqa else {}),
                       'yechim_md': tozala(ybt[0]), 'asl_bet': {'masala': bet(M[:mpos] + mt[:a], 10**9), 'yechim': ybt[1]}})
            kon = keyin
        if kod in ('19n', '18n', '15n', '14n', '13n', '12n', '11n', '10n', '08n', '07n', '05n', '04n', '02n', '01n'): davom_kochir(pp)
        if tozala(kon) and pp and not c.get('qisqa'): pp[-1]['shart_md'] += '\n\n' + tozala(kon)
        if tozala(kon) and c.get('qisqa'): print('  OXIRGI QOLDIQ', kod, n, repr(tozala(kon)[:160]))
        if c.get('tashla'):
            res = []; buf = ''
            for p in pp:
                if c['tashla'](p['raqam'], [q['raqam'] for q in pp]):
                    buf = (buf + '\n\n' + p['kontekst_md'] + '\n\n' + p['shart_md']).strip(); continue
                if buf: p['kontekst_md'] = (buf + '\n\n' + p['kontekst_md']).strip(); buf = ''
                res.append(p)
            if buf and res: res[-1]['kontekst_md'] = (res[-1]['kontekst_md'] + '\n\n' + buf).strip()
            pp = res
        if c.get('kes'):
            for i, p in enumerate(pp):
                k = pp[i + 1]['kontekst_md'] if i + 1 < len(pp) else ''
                p['yechim_md'] = tozala(yech_tozala(p['yechim_md'], p['shart_md'], k, p['kontekst_md']))
        bj = [b.strip() for t in (mt, yec[n][1] if n in yec else '') for b in tozalash.bloklar(t) if tozalash.ball_jadvali(tozalash.RX_IZOH.sub('', b).strip())]
        out.append({'ball_jadvallari': list(dict.fromkeys(bj))[:4], 'n': n, 'kod': f'{kod}{n}', 'nom': c.get('nom', {}).get(n) or re.sub(r'\s*\(.*?ball.*?\)\s*$', '', nom).strip(' .—-:'),
                    'jami_ball': 0, 'ulush': (c.get('ulush') or {}).get(n), 'kirish_md': tozala(kir, 'kirish'), 'punktlar': pp})
    mal = ''
    if c.get('malumot'):
        a, b = c['malumot']; i0 = re.search(a, M, re.M); i1 = re.compile(b, re.M).search(M, i0.end()) if i0 else None
        if i0 and i1: mal = re.sub(r'^#+ ', '### ', M[i0.start():i1.start()], flags=re.M)
    tuzat_qol(kod, out, c['mas'], c.get('yecf') or c.get('yec') or c['mas'], f'{U}/{yil}')
    json.dump({'yil': yil, 'tur': 'nazariy', 'kod': kod, 'mas': c['mas'], 'yec': c.get('yecf') or c.get('yec') or c['mas'], 'manba': c.get('manba', ''), 'malumot_md': tozala(mal), 'masalalar': out},
              open(f'/home/claude/icho/out/asos_{kod}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for m in out:
        print(m['kod'], '|', m['nom'][:44], '|', len(m['punktlar']), ' '.join(p['raqam'] for p in m['punktlar']),
              '| yechimsiz:', ' '.join(p['raqam'] for p in m['punktlar'] if not p['yechim_md']) or '-')
if __name__ == '__main__': yasa(sys.argv[1])
