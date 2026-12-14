import json,collections
w=r'C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\jev\b2w'
out=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\reviewed\batch_2.jsonl'
src=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\candidates\batch_2.jsonl'
S=[json.loads(x) for x in open(src,encoding='utf8')]
R=[json.loads(x) for x in open(out,encoding='utf8')]
assert len(S)==len(R)==314
drop=collections.defaultdict(set)
for l in open(w+'/fixes.txt',encoding='utf8').read().splitlines():
    if l.strip():
        i,s=l.split(' ',1); drop[int(i)].add(s)
cs={}
for l in open(w+'/cs.txt').read().splitlines():
    i,s=l.split(' ',1); cs.setdefault(int(i),set()).add(s)
tot=0;nd=0;res=[]
for i,(a,b) in enumerate(zip(S,R)):
    assert a['security_id']==b['security_id']
    seen=set();m=[]
    for e in b['mask']:
        s=e['s'].strip()
        if len(s)<2 or s in drop[i]: nd+=1;continue
        if s.endswith("'s"): s=s[:-2]
        c=e['case_sensitive'] or (s.isupper() and len(s)<=4) or s in cs.get(i,())
        k=(s.lower() if not c else s,e['type'])
        if k in seen: continue
        seen.add(k); m.append({'s':s,'type':e['type'],'case_sensitive':bool(c)})
    # sanity: every ticker present
    for t in a['tickers']:
        if len(t)>=2: assert any(x['s']==t for x in m),(i,t)
    tot+=len(m); res.append({'security_id':a['security_id'],'mask':m})
open(out,'w',encoding='utf8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in res))
print(len(res),tot,nd)
