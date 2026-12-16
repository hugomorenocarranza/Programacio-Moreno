secret = 7
intents = 0
while intents < 4:
    guess = int(input("Endevina el numero secret (entre 1 i 10): "))
    if guess == secret:
        print("Enhorabona! L'has encertat!.")
        break
    elif guess < secret:
        print("És més gran")
    elif guess > secret:
        print("És més petit")
    intents += 1 
if intents == 4:
    print("Has esgotat els intents. El número secret era el 7")