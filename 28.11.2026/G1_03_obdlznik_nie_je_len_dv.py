#03  Obdĺžnik nie je len dvojica čísel
class Obdlznik:
    def __init__(self, vyska, strana):
        self.vyska = vyska
        self.strana = strana
    def obvod(self):
        return (self.strana * 2) + (self.vyska * 2)
    def plocha(self):
        return self.strana * self.vyska
a = Obdlznik(3, 4)
b = Obdlznik(5, 5)
print(a.plocha(), a.obvod())
print(b.plocha(), b.obvod())