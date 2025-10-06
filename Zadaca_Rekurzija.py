def skraja(s):
    if s == "":
        return ""
    else:
        return s[-1] + skraja(s[:-1])

s = input("Unesite string:")

print(skraja(s))

