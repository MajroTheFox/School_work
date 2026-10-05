
pole = ([[14, 72, 30, 86],
         [18, 49, 30, 48],
         [95, 34, 69, 72],
         [49, 73, 26, 10]])
sucet = 0
pocet_parnych = 0
najvacssia_hodnota = pole[0][0]
for i in range(4):
    print(pole[i])
    for j in range(4):
        sucet += pole[i][j]
        if pole[i][j] % 2 == 0:
            if pole[i][j] != 0:
                pocet_parnych += 1
        if pole[i][j] > najvacssia_hodnota:
            najvacssia_hodnota = pole[i][j]
            najvacssia_hodnota_index = str(i) + ", " + str(j)
print("Sucet cisiel v poli: ", sucet)
print("Pocet parnych cisiel: ", pocet_parnych)
print("Najvacsia hodnota: ", najvacssia_hodnota)
print("Riadok a stlpec najvacsej hodnoty: ", najvacssia_hodnota_index)
#Bonus:
for i in range(4):
    sucet = 0
    for j in range(4):
        sucet += pole[i][j]
    print("Sucet ", pole[i], " je ", sucet)
    