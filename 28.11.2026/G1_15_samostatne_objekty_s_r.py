#15  Samostatné objekty s rovnakým obsahom
class Karta:
    def __init__(self, cislo):
        self.cislo = cislo

a = Karta(7)
b = Karta(7)
print(a.cislo == b.cislo)
print(a is b)
a.cislo = 8
print(a.cislo, b.cislo)
