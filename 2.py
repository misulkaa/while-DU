#Naprogramuj funkciu, ktorá zistí počet párnych cifier daného čísla.

x = int(input())
y = 0
z = 0
while x > 0:
    y = x % 10
    if y % 2 == 0:
        z += 1
    x //= 10
print(z)


