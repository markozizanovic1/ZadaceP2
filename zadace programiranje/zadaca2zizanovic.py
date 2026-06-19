import random

imena = ["Miro", "Stjepan", "Josip", "Toni", "Robert", "Marko", "Ljubo", "Josipa", "Magdalena", "Ivana", "Stipe", "Emanuel", "Petar", "Ivan", "Luka", "Filip", "Lara", "Laura", "Mario", "Ana", "Marija", "Nikolina", "Andrija", "Slaven", "Sebastian", "Marko", "Frano", "Stipan", "Eugen", "Toni", "Dražan", "Matej", "Nives", "Nemanja", "Sara", "Ružica", "Gabrijel", "Darian", "Ivana", "Ivan Stjepan", "Kristian", "Josip", "Tomislav", "Jovan", "Gabrijel", "Mia", "Ante", "Josip", "Ante", "Josip", "Danijel", "Goran", "Zoran Ivan", "Franjo Francisko", "Sergej", "Matej", "Marin", "Sara", "Josip", "Stjepan", "Iva", "Marko", "Sara", "Krešimir", "Magdalena", "Marko", "Mirko", "David", "Ema", "Paul", "Sven", "Natalija", "Petar", "Emanuel", "Helena", "Antonio", "Petar"]

studenti = []
for ime in imena:
    ocjena = random.randint(1, 5)
    student = (ime, ocjena)
    studenti.append(student)

print("Studenti i ocjene:")
for ime, ocjena in studenti:
    print(ime, "-", ocjena)
print()

brojac_ocjena = {}
for ime, ocjena in studenti:
    brojac_ocjena[ocjena] = brojac_ocjena.get(ocjena, 0) + 1

print("Broj ocjena:", brojac_ocjena)

prolaz = 0
for ime, ocjena in studenti:
    if ocjena > 1:
        prolaz += 1

postotak = (prolaz / len(studenti)) * 100
print("Postotak prolaznosti:", postotak, "%")
