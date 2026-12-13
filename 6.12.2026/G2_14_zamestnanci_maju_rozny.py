# 14  Zamestnanci majú rôzny plat

class Zamestnanec:
    def __init__(self, meno):
        self.meno = meno
        self._plat = 0
    def plat(self):
        return self._plat

class StalyZamestnanec:
    def __init__(self, meno, mesacny_plat):
        self.meno = meno
        self.mesacny_plat = mesacny_plat

    def plat(self):
        return self.mesacny_plat

class HodinovyZamestnanec:
    def __init__(self, meno, hodiny, sadzba):
        super().__init__()
        self.meno = meno
        self.hodiny = hodiny
        self.sadzba = sadzba

    def plat(self):
        return self.hodiny * self.sadzba


# Overenie

ludia = [StalyZamestnanec('Eva', 1200), HodinovyZamestnanec('Jan', 10, 8)]
for clovek in ludia:
    print(clovek.meno, clovek.plat())
