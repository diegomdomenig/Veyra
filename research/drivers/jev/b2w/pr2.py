import json,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
L=open(r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\candidates\batch_2.jsonl',encoding='utf8').read().splitlines()
for i in range(a,min(b,len(L))):
    d=json.loads(L[i])
    c=sorted(d['candidates'],key=lambda x:-x['df'])[:22]
    print(i,d['security_id'],'|',','.join(d['tickers']),'|',';'.join(d['names']),'|al:',','.join(d['aliases'][:6]),'|n',d['n'])
    print('   ',' ; '.join(f"{x['s']}:{x['df']}:{x['conc']:.2f}" for x in c))
