# Ixcham solishtirish: python3 solishtir.py <kod> <n> [n2]  — savol (qisqa), maydonlar, rasmiy yechim (qisqa)
import json, os, re, sys
kod = sys.argv[1]; n1 = int(sys.argv[2]); n2 = int(sys.argv[3]) if len(sys.argv) > 3 else n1
A = json.load(open(f'/home/claude/icho/out/asos_{kod}.json')); G = {'KOD': kod}; kf = f'/home/claude/icho/kalit/{kod}.py'
exec(compile(open('/home/claude/icho/skript/kalit_dsl.py').read() + '\n' + open(kf, encoding='utf-8').read(), kf, 'exec'), G); K = G['K']
YP = A['yec'].replace('.md', '_rasmlar'); MP = A['mas'].replace('.md', '_rasmlar')
def q(x, n):
    x = re.sub(r'!\[[^\]]*\]\(([^/)]+)/r(\d+)_b(\d+)\.png\)', lambda g: f"‹{'y' if g[1] == YP and YP != MP else 'm'}{int(g[2])}›", x or ''); x = re.sub(r'\*?Rasmdagi yozuvlar:[^\n]*', '', x)
    x = re.sub(r'\\(mathrm|dfrac|left|right|,|;|quad|text)', '', x); x = re.sub(r'\s*\n\s*', ' / ', re.sub(r'<!--.*?-->|\*\*|\|---[-|]*', '', x)).strip(); return x if len(x) <= n else x[:n] + '…'
for m in A['masalalar']:
    if not n1 <= m['n'] <= n2: continue
    print(f"##### {kod}{m['n']} {m['nom']} ulush={m['ulush']}")
    for p in m['punktlar']:
        k = K.get(p['raqam']); print(f"== {p['raqam']} [{'+'.join(p.get('asl_ball', []))}] S: {q(p['shart_md'], 330)}")
        if not k: print('   KALIT YO\'Q'); continue
        for f in k['maydonlar']:
            t = f"{f['qiymat']} {f['birlik']}" if f['tur'] == 'son' else ((' | '.join(f['variantlar']))[:200] + ' → ' + ' & '.join(f['togri'])) if f['tur'] == 'tanlov' else q(f['kutilgan_md'], 260)
            print(f"   {f['id']}) {f['ball']}b {f['nomi']}{' [oz]' if f.get('oz') else ''}: {t}")
        print('   Y:', q(k.get('yechim') or p['yechim_md'], 620))
