import random

print ("Benvingut al joc del Mastermind!")
secret = []
colors = ["v", "b", "g", "e", "t", "l"]
for i in range(4):
    secret.append(random.choice(colors))
print(secret)



encerts = 0
regulars = 0
ganador = False
error = False
while ganador == False:
    print("Introdueix 4 colors de la següent llista: v, b, g, e, t, l")
    #Faig servir la funció split() per separar els colors introduïts en una llista
    guess = input().split()
    print(guess)
    for c in guess:
        if c not in colors:
            print("Introdueix un color vàlid")
            error = True
            break
    if len(guess) != 4:
        print("Introdueix 4 colors")
        error = True
    if error:
        break
    elif guess == secret:
        print("Has guanyat!")
        ganador = True
    elif len(guess) == 4:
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
        print (usats)
        print(f"{correctes} bés i {regulars} regulars")
        