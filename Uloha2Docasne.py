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
                    absolutneMaximumID = str(tabulka[meraniaIDzoznamIndexov.index(riadokList[0])])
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