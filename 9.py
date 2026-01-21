#zisti, či je číslo symetrické (použi už naprogramovanú funkciu na počet cifier)

x = int(input())
z = 0
y = abs(x)

while x > 0:
    x //= 10
    z += 1

i = 0
while i < z // 2:
    lava = (y // 10**(z- i - 1)) % 10
    prava = (y // 10**i) % 10
    if lava != prava:
        print("neni symetricke")
        break
    i += 1
else:
    print("je symetricke")