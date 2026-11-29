#06  Viac objektov v zozname
class Teplomer:
    def __init__(self, teplota):
        self.teplota = teplota
    def je_horuci(self):
        return self.teplota > 30
merania = [Teplomer(25), Teplomer(34), Teplomer(29), Teplomer(31)]
print(sum(1 for t in merania if t.je_horuci()))
