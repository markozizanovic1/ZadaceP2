def parni(n):
    rezultat = []
    broj = 0
    while broj < n:
        if broj % 2 == 0:
            rezultat.append(broj)
        broj += 1
    return rezultat

def neparni(n):
    rezultat = []
    broj = 1
    while broj < n:
        if broj % 2 != 0:
            rezultat.append(broj)
        broj += 1
    return rezultat

print("Parni brojevi manji od 10:")
for b in parni(10):
    print(b)

print()
print("Neparni brojevi manji od 10:")
for b in neparni(10):
    print(b)
