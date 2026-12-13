# 13  Miestnosť obsahuje svetlá

class Svetlo:
    def __init__(self, nazov, zapnute = False):
        self.nazov = nazov
        self.zapnute = zapnute

    def zapni(self):
        self.zapnute = True

    def vypni(self):
        self.zapnute = False

class Miestnost:
    def __init__(self, nazov, zoznam):
        self.nazov = nazov
        self.svetla = zoznam

    def zapni_vsetky(self):
        for i in range(len(self.svetla)):
            self.svetla[i].zapnute = True

    def pridaj_svetlo(self, svetlo):
        self.svetla.append(svetlo)

    def pocet_zapnutych(self):
        self.pomocna_premenna = 0
        for i in range(len(self.svetla)):
            if self.svetla[i].zapnute:
                self.pomocna_premenna += 1
        return self.pomocna_premenna


# Overenie

strop = Svetlo("Strop")
lampa = Svetlo("Lampa")
chodba = Svetlo("Chodba")
u = Miestnost("Ucebna", [strop, lampa])
c = Miestnost("Chodba", [chodba])
u.zapni_vsetky()
print(u.pocet_zapnutych(), c.pocet_zapnutych())
strop.vypni()
print(u.pocet_zapnutych())
c.pridaj_svetlo(Svetlo("Nocne"))
c.zapni_vsetky()
print(c.pocet_zapnutych())
