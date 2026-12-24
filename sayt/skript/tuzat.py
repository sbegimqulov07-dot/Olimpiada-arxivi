# tuzatma/<kod>.py dagi qo'lda tuzatishlarni asos ma'lumotiga qo'llash. Funksiyalar YORIQNOMA.md da tushuntirilgan.
import glob, os, re
B = '/home/claude/icho'
def tuzat_qol(kod, out, mas, yec, ild):
    f = f'{B}/tuzatma/{kod}.py'
    if not os.path.exists(f): return
    PT = {p['raqam']: p for m in out for p in m['punktlar']}; MS = {m['n']: m for m in out}; xato = []
    MP, YP = mas.replace('.md', '_rasmlar'), yec.replace('.md', '_rasmlar')
    def havola(x):
        """‹m16 b22› → hujjatdagi haqiqiy rasm havolasi"""
        def g(z):
            q = glob.glob(f"{ild}/{YP if z[1] == 'y' else MP}/r{int(z[2]):03d}_b*.png")
            if not q: xato.append('rasm topilmadi ' + z[0]); return z[0]
            b = re.search(r'_b(\d+)\.png', q[0])[1]; return f"![Asl manba, {b}-bet]({YP if z[1] == 'y' else MP}/{os.path.basename(q[0])})"
        return re.sub(r'‹([my])(\d+)(?: b\d+)?›', g, x)
    def joy(raq, qism):
        if qism == 'kirish': return MS[int(raq)], 'kirish_md'
        if raq not in PT: xato.append(f'punkt yo\'q: {raq}'); return {'x_md': ''}, 'x_md'
        return PT[raq], qism + '_md'
    def qoy(d, k, x): d[k] = re.sub(r'\n{3,}', '\n\n', x).strip()
    def izla(raq, qism, p):
        d, k = joy(raq, qism); p = havola(p); n = d[k].count(p)
        if n == 1: return d, k, d[k].index(p), len(p)
        # bo'sh joy/qator farqiga chidamli qidiruv
        rx = re.compile(r'\s+'.join(re.escape(w) for w in p.split())) if p.split() else None; g = list(rx.finditer(d[k])) if rx else []
        if len(g) == 1: return d, k, g[0].start(), g[0].end() - g[0].start()
        xato.append(f'{raq} {qism}: {max(n, len(g))} marta topildi: {p[:70]!r}'); return None
    def toliq(qism):
        def f(raq, matn): d, k = joy(raq, qism); qoy(d, k, havola(matn))
        return f
    def almash(raq, qism, eski, yangi):
        g = izla(raq, qism, eski)
        if g: d, k, i, n = g; qoy(d, k, d[k][:i] + havola(yangi) + d[k][i + n:])
    def ochir(raq, qism, *parcha):
        for x in parcha: almash(raq, qism, x, '')
    def _oraliq(raq, qism, boshi, oxiri):
        a = izla(raq, qism, boshi)
        if not a: return None
        d, k, i, n = a; j = len(d[k])
        if oxiri:
            z = havola(oxiri); j = d[k].find(z, i + n)
            if j < 0: xato.append(f'{raq} {qism}: oxiri topilmadi {oxiri[:60]!r}'); return None
        return d, k, i, j
    def kes(raq, qism, boshi, oxiri=None):
        g = _oraliq(raq, qism, boshi, oxiri)
        if g: d, k, i, j = g; qoy(d, k, d[k][:i] + '\n\n' + d[k][j:])
    def qosh(raq, qism, matn, boshiga=False):
        d, k = joy(raq, qism); qoy(d, k, havola(matn) + '\n\n' + d[k] if boshiga else d[k] + '\n\n' + havola(matn))
    def kochir(raq, qism, boshi, raq2, qism2, oxiri=None, boshiga=True):
        g = _oraliq(raq, qism, boshi, oxiri)
        if g: d, k, i, j = g; x = d[k][i:j]; qoy(d, k, d[k][:i] + '\n\n' + d[k][j:]); qosh(raq2, qism2, x, boshiga)
    def nom(n, x): MS[n]['nom'] = x
    def ulush(u):
        for m in out: m['ulush'] = (u or {}).get(m['n'])
    exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), dict(shart=toliq('shart'), kontekst=toliq('kontekst'), yechim=toliq('yechim'), kirish=lambda n, x: toliq('kirish')(n, x), almash=almash, ochir=ochir, kes=kes, qosh=qosh, kochir=kochir, nom=nom, ulush=ulush, PT=PT, MS=MS, re=re))
    for x in xato: print('  TUZATMA XATO:', x)
