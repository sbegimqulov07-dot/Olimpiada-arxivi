import json,sys,re
d=json.load(open(f'/home/claude/icho/out/asos_{sys.argv[1]}.json')); S=int(sys.argv[3]) if len(sys.argv)>3 else 260; Y=int(sys.argv[4]) if len(sys.argv)>4 else 700
def z(x):
    x=re.sub(r'<!--.*?-->|!\[[^\]]*\]\([^)]*\)','',x,flags=re.S)
    x=re.sub(r'\\(?:mathrm|text|mathbf|left|right|ce|displaystyle|operatorname|mathit)\b','',x); x=re.sub(r'\\d?frac','\\\\f',x)
    x=re.sub(r'\\[,;! ]|\*\*|\\cdot','·' if False else ' ',x); x=re.sub(r'\|[-:| ]+\|\n','',x)
    x=re.sub(r'\*\[?Tarjimon izohi','[TI',x)
    return re.sub(r'\s+',' ',x).strip()
def q(x,n): return x if len(x)<=n else x[:n*2//3]+' ⟨…⟩ '+x[-n//3:]
for m in d['masalalar']:
  if len(sys.argv)>2 and sys.argv[2]!='-' and str(m['n']) not in sys.argv[2].split(','): continue
  print('=====',m['n'],m['nom'])
  for p in m['punktlar']: print(f"## {p['raqam']}: {q(z(p['shart_md']),S)}\n>> {q(z(p['yechim_md']),Y)}")
