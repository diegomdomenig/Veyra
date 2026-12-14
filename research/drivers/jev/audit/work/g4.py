G={122:("General Motors","GM",.95,"General Counsel Millikin retire"),123:("General Motors","GM",.99,"gmignitioncompensation URL"),124:("Amgen","AMGN",.3,"Q3 revenue $5.03B EPS $2.30"),125:("Southern Company","SO",.9,"SO ticker visible in option alert"),132:("Intercept Pharmaceuticals","ICPT",.9,"Global PBC Study Group meta-analysis"),138:("Texas Instruments","TXN",.6,"chip maker Q4 net $825M, Q1 rev guide 3.07-3.33B"),139:("SEI Investments","SEIC",.15,"Next Wave of Financial Planning paper"),140:("J.C. Penney","JCP",.3,"Ackman 13F stake 41.82M shares"),142:("Liberty Global","LBTYA",.9,"De Vijver Belgium controlling stake"),144:("Google","GOOG",.8,"Android for Work, BES12 integration"),147:("GoPro","GPRO",.98,"Hero camera vs Xiaomi Yi"),148:("Fitbit","FIT",.2,"Oppenheimer worst not yet over, consumer confidence low"),151:("Netflix","NFLX",.99,"Netlfix typo, 7:1 split")}
import json
with open('guesses.jsonl','a') as f:
    for i in range(120,160):
        n,t,c,k=G.get(i,(None,None,0,None))
        f.write(json.dumps(dict(i=i,name=n,ticker=t,confidence=c,clue=k))+"\n")
