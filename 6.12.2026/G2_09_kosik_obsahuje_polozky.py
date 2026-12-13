# 09  Košík obsahuje položky

class Polozka:
    def __init__(self, nazov, cena, kusy):
        self.nazov = nazov
        self.cena = cena
        self.kusy = kusy

class Kosik:
    def __init__(self):
        self.polozky = []

    def pridaj(self, polozka):
        self.polozky.append(polozka)

    def suma(self):
        self.pomocna_premenna = 0
        for i in range(len(self.polozky)):
            self.pomocna_premenna += self.polozky[i].kusy * self.polozky[i].cena
        return self.pomocna_premenna


# Overenie

k = Kosik()
k.pridaj(Polozka('Pero', 2, 3))
k.pridaj(Polozka('Zosit', 5, 2))
print(k.suma())
