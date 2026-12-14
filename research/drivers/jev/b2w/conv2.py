import json,sys,re
src=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\candidates\batch_2.jsonl'
out=r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\reviewed\batch_2.jsonl'
L=[json.loads(x) for x in open(src,encoding='utf8').read().splitlines()]
done=len(open(out,encoding='utf8').read().splitlines()) if __import__('os').path.exists(out) else 0
lines=[l for l in open(sys.argv[1],encoding='utf8').read().splitlines() if l.strip()]
m={}
for l in lines:
    i,rest=l.split(' ',1); m[int(i)]=rest
ks=sorted(m); 
assert ks[0]==done,(ks[0],done)
assert ks==list(range(ks[0],ks[0]+len(ks))),'gap'
tm={'n':'name','b':'brand','p':'person','t':'ticker'}
w=open(out,'a',encoding='utf8'); cnt=0
for i in ks:
    d=L[i]; seen={}
    def add(s,t,cs):
        s=s.strip()
        if len(s)<2: return
        k=s.lower() if not cs else s
        if (s,t) in seen: return
        seen[(s,t)]=cs
    for t in d['tickers']:
        add(t,'ticker',len(t)<=3)
        if t.endswith('w') and len(t)>3: add(t[:-1],'ticker',len(t)<=4)
    for part in re.findall(r'([nbpt]):([^;]*)',m[i]):
        ty,body=part
        for s in body.split('|'):
            s=s.strip()
            if not s: continue
            cs=s.endswith('*')
            if cs: s=s[:-1]
            add(s,tm[ty],cs)
    mask=[{'s':s,'type':t,'case_sensitive':cs} for (s,t),cs in seen.items()]
    cnt+=len(mask)
    w.write(json.dumps({'security_id':d['security_id'],'mask':mask},ensure_ascii=False)+'\n')
print('wrote',len(ks),'masks',cnt)
