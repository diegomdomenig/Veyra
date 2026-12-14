import json,sys,importlib
SRC=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\candidates\batch_0.jsonl'
OUT=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\fix\batch_0_fix.jsonl'
L=open(SRC,encoding='utf8').read().splitlines()
mod=importlib.import_module(sys.argv[1])
rows=[]
for line,(sid,N,T,B,P,CS) in mod.S:
    o=json.loads(L[line]); assert o['security_id']==sid,(line,sid,o['security_id'])
    m=[];seen=set()
    for typ,lst in (('name',N),('ticker',T),('brand',B),('person',P)):
        for s in lst:
            if s in seen or len(s)<2: continue
            seen.add(s)
            m.append({"s":s,"type":typ,"case_sensitive": typ=='ticker' or s in CS})
    rows.append({"security_id":sid,"mask":m,"line":line})
with open(OUT,'a',encoding='utf8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
print(len(rows),sum(len(r['mask']) for r in rows))
