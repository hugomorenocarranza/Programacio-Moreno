nom = input("Nom: ")
entrades = int(input("Quantes entrades vols? "))
preu = int(input("Preu per entrada: "))
total = entrades * preu
if entrades >= 4:
    total = total - 5
    print("Descompte aplicat!")
else:
    print("Sense descompte.")
print("Hola " + nom + ", el total a pagar és: " + str(total) + " euros")