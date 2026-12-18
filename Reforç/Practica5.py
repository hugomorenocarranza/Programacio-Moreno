edat = int(input("Edat: "))
h = int(input("Alçada en cm: "))
if input("Tens problemes cardíacs? (si/no): ") == "si":
    te_problemes = True
else:
    te_problemes = False
if edat >= 12 and h > 140 and not te_problemes:
    print("Pots pujar!")
else:
    print("No compleixes els requisits")