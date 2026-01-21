#Naprogramuj funkciu, ktorá vráti počet cifier daného celého čísla.

x = int(input())
z = 0

while x > 0:
    x //= 10
    z += 1

print(z)



