#Naprogramuj funkciu, ktorá vráti ciferný súčet prirodzeného čísla.

n = int(input("Zadaj prirodzené číslo: "))
suma = 0

while n > 0:
    suma += n % 10   # pripočíta poslednú číslicu
    n //= 10         # odstráni poslednú číslicu

print("Ciferný súčet je:", suma)
