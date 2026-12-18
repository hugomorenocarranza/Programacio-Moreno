secreta = ["R", "V", "B", "G"]
jugades = [
    ["R", "B", "V", "G"],
    ["N", "V", "B", "R"],
    ["R", "V", "B", "G"]
]
jugades[1][0] = "G"
print("Jugada 1 modificada:", jugades[1])
for fila in range(3):
    encerts_jugada = 0
    for col in range(4):
        if jugades[fila][col] == secreta[col]:
            encerts_jugada = encerts_jugada + 1
    print("Jugada " + str(fila) + ":", encerts_jugada, "plens")