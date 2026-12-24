# Har punktning konteksti va savol oxiri (ma'lumot noto'g'ri punktga tushmaganini tekshirish): python3 kontekstlar.py <kod> [n1 n2]
import json, re, sys
A = json.load(open(f'/home/claude/icho/out/asos_{sys.argv[1]}.json')); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 999)
YP = A['yec'].replace('.md', '_rasmlar'); MP = A['mas'].replace('.md', '_rasmlar')
def q(x): return re.sub(r'\s*\n\s*', ' / ', re.sub(r'<!--.*?-->|\*\*|\|---[-|]*', '', re.sub(r'!\[[^\]]*\]\(([^/)]+)/r(\d+)_b(\d+)\.png\)', lambda g: f"‹{'y' if g[1] == YP and YP != MP else 'm'}{int(g[2])}›", x))).strip()
for m in A['masalalar']:
    if not a <= m['n'] <= b: continue
    print(f"## {m['n']} KIRISH …{q(m['kirish_md'])[-160:]}")
    for p in m['punktlar']:
        k, s = q(p['kontekst_md']), q(p['shart_md'])
        if k: print(f"  {p['raqam']} K({len(k)}): {k[:230]}{' …… ' + k[-130:] if len(k) > 380 else k[230:]}")
        print(f"  {p['raqam']} S({len(s)}): …{s[-110:]}")
