import re

pattern = r"^I(?=.*[0-5])(?=.*\s).*L$"
unos = input("Unesi tekst:")

if re.search(pattern, unos):
    print("Točno napisano!")
else:
    print("Nije točno napisano!")
