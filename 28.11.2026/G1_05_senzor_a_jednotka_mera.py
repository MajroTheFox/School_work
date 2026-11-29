#05  Senzor a jednotka merania
class Senzor:
    def __init__(self, nazov, jednotka, hodnota):
        self.nazov = nazov
        self.jednotka = jednotka
        self.hodnota = hodnota
    def odcitaj(self):
        return f"{self.nazov}: {self.hodnota} {self.jednotka}"
    def nastav(self, hodnota):
        self.hodnota = hodnota
a = Senzor('Teplota', 'C', 21)
b = Senzor('Tlak', 'kPa', 100)
a.nastav(23)
print(a.odcitaj())
print(b.odcitaj())
