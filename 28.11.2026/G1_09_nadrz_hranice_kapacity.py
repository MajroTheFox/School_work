#09  Nádrž – hranice kapacity
class Nadrz:
    def __init__(self, kapacita):
        self.kapacita = kapacita
        self.aktualne = 0
    def dolievaj(self, litre):
        if litre + self.aktualne <= self.kapacita:
            self.aktualne += litre
            pridane = litre
        else:
            pridane = self.kapacita - self.aktualne
            self.aktualne = self.kapacita
        return pridane
    def odober(self, litre):
        if self.aktualne - litre > 0:
            odobrane = litre
            self.aktualne -= litre
        else:
            odobrane = self.aktualne
            self.aktualne = 0
        return odobrane

n = Nadrz(100)
print(n.dolievaj(70), n.aktualne)
print(n.dolievaj(50), n.aktualne)
print(n.odober(110), n.aktualne)