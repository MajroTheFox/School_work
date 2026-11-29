#13  Záznam histórie v objekte
class Casovac:
    def __init__(self, sekundy = 0):
        self.sekundy = sekundy
        self.historia = []
    def tikaj(self, kolko):
        self.sekundy += kolko
        if len(self.historia) > 0:
            self.historia.append(self.historia[-1] + kolko)
        else:
            self.historia.append(kolko)
    def posledne(self):
        if len(self.historia) > 0:
            return self.historia[-1]
        else:
            return 0

c = Casovac()
c.tikaj(5)
c.tikaj(3)
print(c.sekundy, c.historia)
print(c.posledne())
print(Casovac().posledne())
