#Naprogramuj funkciu, ktorá vráti strednú cifru ( v prípade nepárneho počtu cifier) resp.
# priemer dvoch “stredných” cifier v prípade párneho počtu cifier pôvodného čísla (využite už
# predtým naprogramovanú funkciu na počet cifier daného čísla)

x = int(input())
z = 0
y = abs(x)

while x > 0:
    x //= 10
    z += 1

if z % 2 == 1:
        stred = (y // 10 ** (z // 2)) % 10
        print(stred)
else:
        p = (y // 10 ** (z // 2)) % 10
        p2 = (y // 10 ** (z // 2 - 1)) % 10
        print((p + p2) / 2)