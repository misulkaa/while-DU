#Vypíšte všetkých deliteľov zadaného čísla

n = int(input())
i = 1

while i <= n:
    if n % i == 0:
        print(i)
    i += 1
