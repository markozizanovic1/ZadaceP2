studenti = []
dat = open("rezultati.csv", "r", encoding="utf-8")
for linija in dat:
    linija = linija.strip()
    dijelovi = linija.split(",")
    ime = dijelovi[0]
    prezime = dijelovi[1]
    bodovi = int(dijelovi[2])
    student = (ime, prezime, bodovi)
    studenti.append(student)
dat.close()

print("Studenti koji su polozili:")
for ime, prezime, bodovi in studenti:
    if bodovi > 49:
        print(ime, prezime, "-", bodovi
