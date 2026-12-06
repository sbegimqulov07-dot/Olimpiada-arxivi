# Navbatdan keyingi bo'sh qismni atomar qulflab oladi va uning ma'lumotini chiqaradi.
import json, os, sys
U='/mnt/project-files/Olimpiada_arxivi_UZ'
for cid,stem,src,a,b,m in json.load(open(U+'/_ish/navbat.json')):
    try: os.mkdir(f'{U}/_ish/holat/{cid}.lock')
    except FileExistsError: continue
    print(json.dumps({'id':cid,'stem':stem,'manba_pdf':src,'bet_boshi':a,'bet_oxiri':b,'matn_papka':m},ensure_ascii=False)); sys.exit(0)
print('NAVBAT_BOSH')
