numI = int(input("Escriu un nombre inicial\n"))
numF = int(input("Escriu un nombre final\n"))
print("Multiples de tres trobats:")
for i in range(numI, numF + 1):
    if i % 3 == 0:
        print(i)