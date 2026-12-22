import json,sys
d=json.load(open(f'/home/claude/icho/out/asos_{sys.argv[1]}.json')); f=lambda x,n:x.replace('\n',' ')[:n]
for m in d['masalalar']:
  if len(sys.argv)>2 and str(m['n']) not in sys.argv[2].split(','): continue
  for p in m['punktlar']:
    print(p['raqam'],'K',len(p['kontekst_md']),f(p['kontekst_md'],30),'| S',len(p['shart_md']),f(p['shart_md'],40),'…',p['shart_md'][-30:].replace('\n',' '),'| Y',len(p['yechim_md']),f(p['yechim_md'],25),'…',p['yechim_md'][-45:].replace('\n',' '))
