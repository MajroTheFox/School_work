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
#print("K a M: ", zoznamKoduAMnozstva)
for i in range(len(zoznamKoduAMnozstva)):
    x = input()#Tu sa zadávajú príkazy.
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
    #print("K a M z: ", zoznamKoduAMnozstva)
for i in range(len(sklad)):
    sklad[i][2] = zoznamKoduAMnozstva[sklad[i][0]]
print(f"Počet prijatých pohybov: {prijatePohyby}    Počet odmietnutých pohybov: {odmietnutePohyby}    Počet prijatých riadkov: {prijateRiadky}    Počet odmietnutých riadkov: {odmietnuteRiadky}")
print("Odmnietnuté riadky: ")
for i in range(len(odmietnuteRiadkyZoznam)):
    print(odmietnuteRiadkyZoznam[i])
prvyReport()




#Tu je druhá úloha:
tabulka = ([["M1", "Motor", 80],
            ["P1", "CPU", 70],
            ["V1", "Ventilátor", 45],
            ["G1", "Generátor", 90],
            ["S1", "Svetlo", 40]])
meraniaTabulka = []#Druhá tabuľka, ktorú neskôr využijem.
meraniaIDzoznamIndexov = []
platneMerania = 0
nemplatneMerania = 0
chybneMerania = 0
alarmy = 0
alarmyIDSet = ""
nealarmyIDSet = ""
absolutneMaximumID = ""
absolutneMaximumHodnota = 0
for i in range(len(tabulka)):
    meraniaTabulka.append([tabulka[i][0]])
    meraniaIDzoznamIndexov.append(meraniaTabulka[i][0])
#print(meraniaTabulka)
#print(meraniaIDzoznamIndexov)
def stringInList(stringus, listus):#Moja špeci funkcia na zistenie, či sa v 2D poli nachádza string
    vystup = False
    for EpsteinCounter in range(len(listus)):
        if stringus in listus[EpsteinCounter]:
            vystup = True
    return vystup
for i in range(18):
    riadok = input()#Sem sa zadávajú tie riadky.
    if riadok.count(";") == 3 and riadok.count(";;") == 0:#Kontrola syntaxe
        riadokList = riadok.rsplit(";")
        #print(riadokList)#Na kontrolu
        if stringInList(riadokList[0], tabulka) and stringInList(riadokList[1], tabulka) and len(riadokList) == 4:#Ďaľšia kontrola syntaxe
            if riadokList[2] != "chyba":
                platneMerania += 1
                meraniaTabulka[meraniaIDzoznamIndexov.index(riadokList[0])].append(riadokList[2])
                #print(meraniaTabulka)#Na kontrolu
                if float(riadokList[2]) > float(tabulka[meraniaIDzoznamIndexov.index(riadokList[0])][2]):
                    alarmy += 1
                    if riadokList[0] not in alarmyIDSet:
                        alarmyIDSet = alarmyIDSet + riadokList[0] + " "
                else:
                    if riadokList[0] not in nealarmyIDSet:
                        nealarmyIDSet = alarmyIDSet + riadokList[0] + " "
                if absolutneMaximumHodnota < float(riadokList[2]):
                    absolutneMaximumHodnota = float(riadokList[2])
                    absolutneMaximumID = riadok#str(tabulka[meraniaIDzoznamIndexov.index(riadokList[0])])
            else:
                chybneMerania += 1
        else:
            nemplatneMerania += 1
    else:
        nemplatneMerania += 1

for i in range(len(meraniaTabulka)):#Priemer, min a max setup
    if len(meraniaTabulka[i]) > 1:
        priemerMerani = 0
        minMerani = float(meraniaTabulka[i][1])
        maxMerani = float(meraniaTabulka[i][1])
        for j in range(len(meraniaTabulka[i]) - 1):
            priemerMerani += float(meraniaTabulka[i][j + 1])
            if float(meraniaTabulka[i][j + 1]) < minMerani:
                minMerani = float(meraniaTabulka[i][j + 1])
            if float(meraniaTabulka[i][j + 1]) > maxMerani:
                maxMerani = float(meraniaTabulka[i][j + 1])
        priemerMerani = round((priemerMerani / float(float(len(meraniaTabulka[i]) - 1))), 2)
        meraniaTabulka[i].append(priemerMerani)
        meraniaTabulka[i].append(minMerani)
        meraniaTabulka[i].append(maxMerani)
#print(meraniaTabulka)#Na kontrolu
for i in range(len(meraniaTabulka)):#Výpis min, max a priemeru
    if len(meraniaTabulka[i]) > 1:
        print(f"{meraniaTabulka[i][0]}    Priemer: {meraniaTabulka[i][len(meraniaTabulka[i]) - 3]}    Min: {meraniaTabulka[i][len(meraniaTabulka[i]) - 2]}    Max: {meraniaTabulka[i][len(meraniaTabulka[i]) - 1]}")
print(f"Počet alarmov: {alarmy}")#Výpis alarmov
print("ID alarmov: ", alarmyIDSet)
print("ID snímačov bez alarmu: ", nealarmyIDSet)
print("Počet platných meraní: ", platneMerania)
print("Počet chybných meraní: ", chybneMerania)
print("Počet meraných senzorov: ", len(meraniaTabulka))
print("Absolútne maximum: ", absolutneMaximumID)
for i in range(len(meraniaTabulka)):#Výpis prvého a posledného merania + stúpa/klesá a rozdiel
    if len(meraniaTabulka[i]) > 1:
        if len(meraniaTabulka[i]) > 5:
            klesaniostupaniofaskalapinoszajuslabopremenna = "BEZ ZMENY"
            if meraniaTabulka[i][1] < meraniaTabulka[i][len(meraniaTabulka) - 2]:
                klesaniostupaniofaskalapinoszajuslabopremenna = "STÚPA"
            if meraniaTabulka[i][1] > meraniaTabulka[i][len(meraniaTabulka) - 2]:
                klesaniostupaniofaskalapinoszajuslabopremenna = "KLESÁ"
            rozdiel = float(meraniaTabulka[i][1]) - float(meraniaTabulka[i][len(meraniaTabulka) - 2])
            print(f"{meraniaTabulka[i][0]}    Prvé meranie: {meraniaTabulka[i][1]}    Posledné meranie:    {meraniaTabulka[i][((len(meraniaTabulka)) - 2)]}    {klesaniostupaniofaskalapinoszajuslabopremenna}    Rozdiel: {rozdiel}")
        else:
            print(meraniaTabulka[i][0], "    NEDÁ SA URČIŤ")
najvacsirozdiel = 0
for i in range(len(meraniaTabulka)):#Najväčší rozdiel
    if len(meraniaTabulka[i]) > 1:
        if najvacsirozdiel < float(meraniaTabulka[i][-1]) - float(meraniaTabulka[i][-2]):
            najvacsirozdiel = float(meraniaTabulka[i][-1]) - float(meraniaTabulka[i][-2])
            senzorsnajvacsimrozdielom = meraniaTabulka[i][0]
print("Senzor s najväčším rozdielom: ", senzorsnajvacsimrozdielom)