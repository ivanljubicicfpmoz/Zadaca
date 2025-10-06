def generator_parni(granica):
    broj=0
    while broj<granica:
        yield broj
        broj+=2

def generator_neparni(granica):
    broj=1
    while broj<granica:
        yield broj
        broj+=2

n=int(input("Unesite granicu:"))

print("Parni brojevi:")
for x in generator_parni(n):
    print(x)

print("Neparni brojevi:")
for x in generator_neparni(n):
    print(x)
