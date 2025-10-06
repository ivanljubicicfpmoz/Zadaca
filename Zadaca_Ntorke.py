import csv
with open('rezultati_25.csv', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    studenti = [tuple(row[:3]) for row in reader]

def prezime(tup):
    return tup[1]

sort = sorted(studenti, key=prezime)
brojac_ocjena = {
    'Nedovoljan': 0,
    'Dovoljan'  : 0,
    'Dobar'     : 0,
    'Vrlo dobar': 0,
    'Izvrstan'  : 0}

for ime, prezime, bodovi in sort:
    if int(bodovi)<50:
        brojac_ocjena['Nedovoljan']+=1
    elif int(bodovi)<65:
        brojac_ocjena['Dovoljan']+=1
    elif int(bodovi)<80:
        brojac_ocjena['Dobar']+=1
    elif int(bodovi)<90:
        brojac_ocjena['Vrlo dobar']+=1
    else:
        brojac_ocjena['Izvrstan']+=1

print("Ocjene")
for ocjena in brojac_ocjena:
    print(ocjena, ":", brojac_ocjena[ocjena])
