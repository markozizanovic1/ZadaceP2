#Napisati program koji generira kvadratnu matricu dimenzija 7x7.
#Elementi su nasumični brojevi od 1 do 9.
#Zatim napisati program koji računa zbroj elemenata na rubovima matrice.

import random

matrica = []
for i in range(7):
    red = []
    for j in range(7):
        broj = random.randint(1, 9)
        red.append(broj)
        matrica.append(red)

print("Matrica 7x7:")
for red in matrica:
    print(red)
print()

zbroj = 0

for j in range(7):
    zbroj += matrica[0][j]

for j in range(7):
    zbroj += matrica [6][j]
    
for i in range(1, 6):
    zbroj += matrica[i][0]
    zbroj += matrica[i][6]

print("Zbroj rubnih elemanta:", zbroj)    
    
