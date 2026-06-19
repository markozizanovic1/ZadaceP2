import re

unos = input("Unesi string: ")

regex = r"^M.*[0-5].* .*Ž$"

rezultat = re.search(regex, unos)

if rezultat:
    print("Podudaranje pronadjeno!")
    print(rezultat.group())
else:
    print("Nema podudaranja!")
