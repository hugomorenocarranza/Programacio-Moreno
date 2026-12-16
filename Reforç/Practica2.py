numeros = [12, 7, 5, 20, 33, 8, 14, 9]
suma_parells = 0
comptador_senars = 0
for n in numeros:
    if n % 2 == 0:
        suma_parells += n
        print("Parell trobat:", n)
    else:
        comptador_senars += 1
print("La suma dels parells és:", suma_parells)
print("Total de numeros de senars: ", comptador_senars)