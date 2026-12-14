import json,sys
L=open(r'C:\Users\diego\Documents\Dev\Veyra\data\research\news_jev\aliases\candidates\batch_0.jsonl',encoding='utf8').read().splitlines()
a,b=int(sys.argv[1]),int(sys.argv[2])
idx=[i for i in list(range(25,100))+[311] if a<=i<=b]
for i in idx:
    o=json.loads(L[i])
    c=[x for x in o['candidates']][:25]
    print(i,o['security_id'],o['tickers'],o['names'],o['aliases'],o['n'])
    print('   ',' | '.join(f"{x['s']}:{x['df']}:{x['conc']:.2f}" for x in c))
