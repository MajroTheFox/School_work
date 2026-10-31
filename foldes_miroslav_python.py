#Tu je prvá úloha
sklad = ([["R100", "Rezistor", 18, 10, 0.05],
         ["LED-R", "LED", 3, 5, 0.30],
         ["C220", "Kondenzátor", 0, 6, 0.45],
         ["SW01", "Spínač", 11, 4, 1.20],
         ["R220", "Rezistor", 4, 8, 0.06],
         ["D1", "Dióda", 7, 5, 0.18],
         ["LED-G", "LED", 6, 5, 0.35],
         ["C100", "Kondenzátor", 3, 4, 0.25]])
def prvyReport():
    pocetVsetkychKusov = 0
    hodnotaSkladu = 0
    cenaPolozkySNajvyssouCenovouHodnotou = 0
    nedostatkovyTovar = []
    jedinecneKategorie = {}
    for i in range(len(sklad)):
        if sklad[i][2] == 0:
            stav = "VYPREDANÉ"
            nedostatkovyTovar.append(sklad[i][0])
        elif int(sklad[i][2]) < int(sklad[i][3]):
            stav = "NEDOSTATOK"
            nedostatkovyTovar.append(sklad[i][0])
        else:
            stav = "OK"
        pocetVsetkychKusov += int(sklad[i][2])
        hodnotaSkladu += int(sklad[i][2]) * int(sklad[i][4])
        if int(sklad[i][2]) * int(sklad[i][4]) > cenaPolozkySNajvyssouCenovouHodnotou:
            cenaPolozkySNajvyssouCenovouHodnotou = int(sklad[i][2]) * int(sklad[i][4])
            kodPolozkySNajvyssouCenovouHodnotou = sklad[i][0]
        print(f"Kód: {sklad[i][0]}    Kategória: {sklad[i][1]}    Množstvo: {sklad[i][2]}    Stav zásoby: {stav}    Hodnota položky: {round((int(sklad[i][2]) * float(sklad[i][4])), 2)}")
    print(f"Počet rôznych položiek: {len(sklad)}    Počet všetkých kusov: {pocetVsetkychKusov}    Hodnota skladu: {round(hodnotaSkladu, 2)}    Kód položky s najvyššou cenovou hodnotou: {kodPolozkySNajvyssouCenovouHodnotou}")
    nedostatkovyTovarZoradene = sorted(nedostatkovyTovar)
    for i in range(len(nedostatkovyTovar)):
        print(f"Nedostatkový Kód: {nedostatkovyTovarZoradene[i]}")

    for i in range(len(sklad)):
        jedinecneKategorie[sklad[i][1]] = 0
    for i in range(len(sklad)):
        jedinecneKategorie[sklad[i][1]] += int(sklad[i][2])
    print(f"Jedinečné kategórie: {jedinecneKategorie}")
prvyReport()
prijateRiadky = 0
odmietnuteRiadky = 0
prijatePohyby = 0
odmietnutePohyby = 0
odmietnuteRiadkyZoznam = []
zoznamKoduAMnozstva = {}
for i in range(len(sklad)):
    zoznamKoduAMnozstva[sklad[i][0]] = sklad[i][2]
print("K a M: ", zoznamKoduAMnozstva)
for i in range(len(zoznamKoduAMnozstva)):
    x = input()
    if ";" in x:
        y = x.rsplit(";")
        if y[0] in zoznamKoduAMnozstva:
            if zoznamKoduAMnozstva[y[0]] + int(y[1]) > 0:
                zoznamKoduAMnozstva[y[0]] += int(y[1])
                prijateRiadky += 1
                prijatePohyby += 1
            else:
                odmietnuteRiadky += 1
                odmietnuteRiadkyZoznam.append(x)
                odmietnutePohyby += 1
        else:
            odmietnuteRiadky += 1
            odmietnuteRiadkyZoznam.append(x)
    else:
        odmietnuteRiadky += 1
        odmietnuteRiadkyZoznam.append(x)
    print("K a M z: ", zoznamKoduAMnozstva)
for i in range(len(sklad)):
    sklad[i][2] = zoznamKoduAMnozstva[sklad[i][0]]
print(f"Počet prijatých pohybov: {prijatePohyby}    Počet odmietnutých pohybov: {odmietnutePohyby}    Počet prijatých riadkov: {prijateRiadky}    Počet odmietnutých riadkov: {odmietnuteRiadky}")
print("Odmnietnuté riadky: ")
for i in range(len(odmietnuteRiadkyZoznam)):
    print(odmietnuteRiadkyZoznam[i])
prvyReport()

#Tu je druhá úloha:
