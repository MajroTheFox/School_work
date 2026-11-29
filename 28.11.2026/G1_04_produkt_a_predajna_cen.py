#04  Produkt a predajná cena
class Produkt:
    def __init__ (self, nazov, cena):
        self.nazov = nazov
        self.cena = cena
    def cena_s_dph(self, sadzba):
        return self.cena * (1+(sadzba/100))
    def lacnejsi_ako(self, limit):
        return self.cena < limit
p = Produkt('Kabel', 8)
print(p.cena_s_dph(20))
print(p.lacnejsi_ako(10), p.lacnejsi_ako(5))
