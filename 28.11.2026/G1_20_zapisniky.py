#20  Záverečná úloha: denník a práca s kópiami
import copy

class Zapisnik:
    jednotka = "C"
    def __init__(self, nazov):
        self.nazov = nazov
        self.zaznamy = []
    def pridaj(self, text):
        self.zaznamy.append(text)
    def pocet(self):
        return len(self.zaznamy)

a = Zapisnik("A")
b = Zapisnik("B")
odkaz = a
a.pridaj("Meranie 1")
odkaz.pridaj("Meranie 2")
print(a.pocet(), b.pocet())
print(a is odkaz, a is b)
Zapisnik.jednotka = "K"
print(a.jednotka, b.jednotka)
a.jednotka = "C"
print(a.jednotka, b.jednotka)
plytka = copy.copy(a)
hlboka = copy.deepcopy(a)
a.pridaj("Meranie 3")
print(plytka.pocet(), hlboka.pocet())
