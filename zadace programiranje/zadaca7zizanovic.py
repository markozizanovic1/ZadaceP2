def pozdrav(ime):
    return "Pozdrav " + ime + "!"

def dobrodosao(ime):
    return "Dobrodosao " + ime + "!"

def pozovi_funkciju(funkcija):
    poruka = funkcija("Marko")
    print(poruka)

pozovi_funkciju(pozdrav)
pozovi_funkciju(dobrodosao)
