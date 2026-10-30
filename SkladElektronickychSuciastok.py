sklad = ([["R100", "Rezistor", 18, 10, 0.05],
         ["LED-R", "LED", 3, 5, 0.30],
         ["C220", "Kondenzátor", 0, 6, 0.45],
         ["SW01", "Spínač", 11, 4, 1.20],
         ["R220", "Rezistor", 4, 8, 0.06],
         ["D1", "Dióda", 7, 5, 0.18],
         ["LED-G", "LED", 6, 5, 0.35],
         ["C100", "Kondenzátor", 3, 4, 0.25]])

pocetVsetkychKusov = 0
hodnotaSkladu = 0
cenaPolozkySNajvyssouCenovouHodnotou = 0
nedostatkovyTovar = []
jedinecneKategorie = {}
for i in range(len(sklad)):
    if sklad[i][2] == 0:
        stav = "VYPREDANÉ"
        nedostatkovyTovar.append(sklad[i][0])
    elif sklad[i][2] < sklad[i][3]:
        stav = "NEDOSTATOK"
        nedostatkovyTovar.append(sklad[i][0])
    else:
        stav = "OK"
    pocetVsetkychKusov += sklad[i][2]
    hodnotaSkladu += sklad[i][2] * sklad[i][4]
    if sklad[i][2] * sklad[i][4] > cenaPolozkySNajvyssouCenovouHodnotou:
        cenaPolozkySNajvyssouCenovouHodnotou = sklad[i][2] * sklad[i][4]
        kodPolozkySNajvyssouCenovouHodnotou = sklad[i][0]
    print(f"Kód: {sklad[i][0]}    Kategória: {sklad[i][1]}    Množstvo: {sklad[i][2]}    Stav zásoby: {stav}    Hodnota položky: {round((sklad[i][2] * sklad[i][4]), 2)}")
print(f"Počet rôznych položiek: {len(sklad)}    Počet všetkých kusov: {pocetVsetkychKusov}    Hodnota skladu: {round(hodnotaSkladu, 2)}    Kód položky s najvyššou cenovou hodnotou: {kodPolozkySNajvyssouCenovouHodnotou}")
nedostatkovyTovarZoradene = sorted(nedostatkovyTovar)
for i in range(len(nedostatkovyTovar)):
    print(f"Nedostatkový Kód: {nedostatkovyTovarZoradene[i]}")

for i in range(len(sklad)):
    jedinecneKategorie[sklad[i][1]] = 0
for i in range(len(sklad)):
    jedinecneKategorie[sklad[i][1]] += sklad[i][2]
print(f"Jedinečné kategórie: {jedinecneKategorie}")
