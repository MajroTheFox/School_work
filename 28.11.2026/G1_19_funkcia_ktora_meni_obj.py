#19 Funkcia, ktorá mení objekt
class PocitadloBalikov:
    def __init__(self, pocet = 0):
        self.pocet = pocet
    def pridaj(self):
        self.pocet += 1
def zvys(pocitadlo):
    PocitadloBalikov.pridaj(pocitadlo)

p = PocitadloBalikov()
odkaz = p
zvys(p)
print(p.pocet, odkaz.pocet)
print(p is odkaz)
