#Naprogramuj funkciu, ktorá dané číslo vypíše odzadu.

x = int(input())
opacne = 0
while x > 0:
    y = x % 10
    opacne = opacne*10 + y
    x //= 10
print(opacne)