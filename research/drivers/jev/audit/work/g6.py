G={200:("Visa","V",.9,"V ticker in option alert"),201:("Time Warner","TWX",.9,"Barron's URL time-warner"),202:("Brocade","BRCD",.95,"Fibre Channel, purchase of Ruckus"),204:("Molson Coors","TAP",.97,"AB InBev/SABMiller, Miller brand US JV"),206:("Endo/Par","ENDP",.15,"generic Seroquel XR shipment"),211:("LivePerson","LPSN",.35,"partnership with Twilio, voice messaging"),216:("Incyte","INCY",.7,"7 registrational trials, 5 tumor types, with Keytruda"),218:("Fiat Chrysler","FCAU",.9,"EUR 115-120B revenue, EBIT >7.0B"),227:("SeaWorld","SEAS",.7,"DoJ investigation film previously disclosed June"),229:("Ulta Beauty","ULTA",.5,"$314 to $189.50, Cleveland Research, retail"),231:("Arbutus Biopharma","ABUS",.6,"lipid nanoparticle licensee, EMA accelerated assessment"),234:("Fossil Group","FOSL",.75,"watches, NY Post epic blowup")}
import json
with open('guesses.jsonl','a') as f:
    for i in range(200,239):
        n,t,c,k=G.get(i,(None,None,0,None))
        f.write(json.dumps(dict(i=i,name=n,ticker=t,confidence=c,clue=k))+"\n")
