
import random

print ("Benvingut al joc del Mastermind!")
secret = []
colors = ["v", "b", "g", "e", "t", "l"]
for i in range(4):
    secret.append(random.choice(colors))
print(secret)
print("Introdueix 4 colors de la següent llista: v, b, g, e, t, l")
print("Escriu-los separats per espais, per exemple: v b g e")



encerts = 0
regulars = 0
ganador = False
error = False
while ganador == False:
    error = False
    #Faig servir la funció split() per separar els colors introduïts en una llista
    guess = input().split()
    print(guess)
    for c in guess:
        if c not in colors:

            print("Introdueix un color vàlid(v, b, g, e, t, l) y amb espais entre ells")
            error = True
            break
            #Faig servir la funció break per sortir del bucle for si hi ha un color invàlid
    if len(guess) != 4:
        print("Introdueix 4 colors")
        error = True
    if error == False:
        if guess == secret:
            print("Has guanyat!")
            ganador = True
        else:
            correctes = 0
            regulars = 0
            usats = []
            for i in range(4):
                if guess[i] == secret[i]:
                    correctes += 1
                    usats.append(i)
            print (usats)
            for i in range(4):
                for j in range(4):
                    if guess[i] == secret[j] and i != j and i not in usats and j not in usats:
                        regulars += 1
                        usats.append(i)
                        usats.append(j)
            print (usats)
            print(f"{correctes} béns i {regulars} regulars")
