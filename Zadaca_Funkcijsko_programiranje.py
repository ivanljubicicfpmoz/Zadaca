def pozdrav(ime):
    return "Pozdrav" + ime

dobrodosli = lambda ime: "Dobrodošao" + ime

upis = input("Ime:")
ispis = lambda naziv: naziv(upis)

print(ispis(pozdrav))
print(ispis(dobrodosli))
