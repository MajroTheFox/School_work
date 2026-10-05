n = int(input("Zadaj cislo n (napr. 5): "))
riadok = 0
odpoved = ""
for i in range(n):
    riadok += 1
    stlpec = 0
    odpoved = ""
    for j in range(n):
        stlpec += 1
        odpoved += str(riadok * stlpec) + "   "
    print(odpoved)