from random import randint

imena = ['Karlo', 'Ana-Marija', 'Antonio', 'Marko', 'Matea', 'Vice', 'Sara', 'Ivana', 'Ante', 'Ivan Entoni', 'Tonka', 'Antonio', 'Mateo', 'Mateo', 'Josip', 'Marko', 'Tino', 'Azer', 'Tomislava', 'Katarina',
         'Karlo', 'David', 'Ivan', 'Petar', 'Marija', 'Antonio', 'Mario', 'Josip', 'Leonardo', 'Antonio', 'Renato', 'Matej', 'Matej', 'Jozo Matej', 'Petar', 'Ivan', 'Stjepan','Petar', 'Dražen', 'Zvonimir',
         'Marin', 'Antonio', 'Stipe', 'Ana', 'Mate', 'Miroslav', 'Karlo', 'Marino', 'Mija', 'Kristijan', 'Ante', 'Ana', 'Iva', 'Mladen', 'Ivan', 'Frano', 'Mate', 'Mateo', 'Harun']

rezultati = []
brojac = dict()

for i in imena:
    ocjena = randint(1,5)
    rezultati.append(ocjena)

for i in rezultati:
    if i in brojac:
        brojac[i]+=1
    else:
        brojac[i]=1
 
for i in brojac:
    print("\nDobivena ocjena ", i,":",brojac[i])

polozili = 0
for i in brojac:
    if i!=1:
        polozili+= brojac[i]

print("\nProlaznost:", round(polozili/len(rezultati),2)*100,"%")
