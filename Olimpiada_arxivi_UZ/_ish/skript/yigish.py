# Qismlarni yig'ib, har bir manba fayl uchun <stem>_UZ.md va <stem>_UZ.docx yaratadi.
import json, os, re, subprocess, sys, glob, shutil
U='/mnt/project-files/Olimpiada_arxivi_UZ'
q=json.load(open(U+'/_ish/navbat.json'))
files={f['stem']:f for f in json.load(open(U+'/_ish/fayllar.json'))}
only=set(sys.argv[1:])
by={}
for cid,stem,src,a,b,_ in q: by.setdefault(stem,[]).append((cid,a,b,src))
RX=re.compile(r'^\s*\[\[RASM:(\d+)(?::(\d+)\s*-\s*(\d+))?\]\]\s*$')
def crop(src,page,y0,y1,out):
    tmp=out[:-4]
    subprocess.run(['pdftoppm','-r','130','-png','-singlefile','-f',str(page),'-l',str(page),src,tmp],check=True)
    from PIL import Image
    im=Image.open(tmp+'.png'); w,h=im.size
    a=max(0,int(h*(y0-8)/100)); b=min(h,int(h*(y1+8)/100))
    if b-a<20: a,b=0,h
    im.crop((0,a,w,b)).convert('L').save(out,optimize=True)
    if tmp+'.png'!=out: os.remove(tmp+'.png')
done=[]
for stem,parts in by.items():
    if only and stem not in only: continue
    if not all(os.path.exists(f'{U}/_ish/holat/{c}.done') and os.path.exists(f'{U}/_ish/qismlar/{c}.md') for c,*_ in parts): continue
    f=files[stem]; org,year=f['rel'].split('/')[:2]
    outdir=f'{U}/{org}/{year}'; os.makedirs(outdir,exist_ok=True)
    imgdir=f'{outdir}/{stem}_UZ_rasmlar'; os.makedirs(imgdir,exist_ok=True)
    lines=[]; n=0
    for c,a,b,src in parts:
        for ln in open(f'{U}/_ish/qismlar/{c}.md',encoding='utf-8').read().splitlines():
            m=RX.match(ln)
            if m:
                p=int(m.group(1)); y0=int(m.group(2) or 0); y1=int(m.group(3) or 100)
                n+=1; name=f'r{n:03d}_b{p}.png'
                try:
                    crop(src,p,y0,y1,f'{imgdir}/{name}')
                    lines.append(f'![Asl manba, {p}-bet]({stem}_UZ_rasmlar/{name})')
                except Exception as e:
                    lines.append(f'*[Rasm: asl manbaning {p}-beti]*')
            else: lines.append(ln)
    md='\n'.join(lines)+'\n'
    mdp=f'{outdir}/{stem}_UZ.md'; open(mdp,'w',encoding='utf-8').write(md)
    if n==0: shutil.rmtree(imgdir,ignore_errors=True)
    r=subprocess.run(['pandoc',mdp,'-f','markdown+tex_math_dollars+subscript+superscript+pipe_tables-yaml_metadata_block-smart-implicit_figures','-o',f'{outdir}/{stem}_UZ.docx','--resource-path',outdir],capture_output=True,text=True)
    done.append((stem, r.returncode, r.stderr.strip()[:300]))
for d in done: print(*d)
