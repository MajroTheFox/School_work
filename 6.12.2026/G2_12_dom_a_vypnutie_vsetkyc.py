# 12  Dom a vypnutie všetkých zariadení

class Spotrebic:
    def __init__(self, nazov, zapnuty = False):
        self.nazov = nazov
        self.zapnuty = zapnuty

    def zapni(self):
        self.zapnuty = True

    def vypni(self):
        self.zapnuty = False

class Dom:
    def __init__(self):
        self.spotrebice = []

    def pridaj(self, s):
        self.spotrebice.append(s)

    def vypni_vsetko(self):
        for i in range(len(self.spotrebice)):
            self.spotrebice[i].zapnuty = False

    def pocet_zapnutych(self):
        self.pomocna_premenna = 0
        for i in range(len(self.spotrebice)):
            if self.spotrebice[i].zapnuty:
                self.pomocna_premenna += 1
        return self.pomocna_premenna


# Overenie

a = Spotrebic('TV')
b = Spotrebic('Lampa')
a.zapni(); b.zapni()
d = Dom()
d.pridaj(a); d.pridaj(b)
print(d.pocet_zapnutych())
d.vypni_vsetko()
print(d.pocet_zapnutych(), a.zapnuty)
