#11  Počítadlo výrobkov
class Pocitadlo:
    def __init__(self, nazov, start = 0):
        self.nazov = nazov
        self.kolo = start
    def pridaj(self, kolo = 1):
        self.kolo += kolo
    def vynuluj(self):
        self.kolo = 0
    def aktualny_stav(self):
        return self.kolo

a = Pocitadlo("Linka A", 10)
b = Pocitadlo("Linka B")
a.pridaj()
a.pridaj(4)
b.pridaj(2)
print(a.aktualny_stav(), b.aktualny_stav())
a.vynuluj()
print(a.aktualny_stav(), b.aktualny_stav())
