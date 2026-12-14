G={3:("Gilead Sciences","GILD",.95,"HCV, QUAD HIV franchise, 7977"),4:("Lazard","LAZ",.5,"operating revenue $1,884M, adjusted net income"),6:("Itron","ITRI",.9,"acquire SmartSynch"),10:("Oncothyreon","ONTY",.5,"Stimulax trial; analyst"),11:("Williams Companies","WMB",.45,"integrated gas, Rocky Mountains, midstream"),13:("Best Buy","BBY",.8,"CEO search, interim CEO Mike, Higgins Victor"),14:("Coca-Cola Enterprises","CCE",.9,"CCE, Northwest Europe and Nordics volume"),20:("Yahoo","YHOO",.95,"Company A!, Burning Love, search and e-mail"),22:("Parexel","PRXL",.4,"central lab, Pfizer relationship"),25:("Boeing","BA",.95,"KC-46A tanker"),26:("Cintas","CTAS",.4,"2013 revenue $4.31B, job growth"),31:("JPMorgan Chase","JPM",.95,"Card Services, Consumer & Community Banking")}
import json
with open('guesses.jsonl','w') as f:
    for i in range(40):
        n,t,c,k=G.get(i,(None,None,0,None))
        f.write(json.dumps(dict(i=i,name=n,ticker=t,confidence=c,clue=k))+"\n")
