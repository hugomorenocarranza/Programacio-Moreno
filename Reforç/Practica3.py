numI = int(input("Nombre inicial: "))
numF = int(input("Nombre final: "))
print("Multiples de 3 trobats:")
for i in range(numI, numF + 1):
    if i == 0:
        continue
    elif i % 3 == 0:
        print(i)