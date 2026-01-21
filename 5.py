#Z viacciferného čísla vytvor dve čísla. Prvé bude obsahovať cifry na párnych miestach
# (párne miesta počítame odzadu)
# a druhé bude obsahovať cifry na nepárnych miestach
# (odzadu) Príklad: a=457812 prve=174 druhe=285


a = int(input())

parna= 0
neparna = 0
pozicia = 1

while a > 0:
    cifra = a % 10
    if pozicia % 2 == 0:
        parna= parna * 10 + cifra
    else:
        neparna = neparna * 10 + cifra
    a //= 10
    pozicia += 1

print(parna)
print(neparna)

