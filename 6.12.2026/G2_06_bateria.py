# 06  Batéria s kontrolovaným stavom

class Bateria:
    def __init__(self, hodnota):
        if 0 <= hodnota <= 100:
            self._percenta = hodnota
        else:
            raise ValueError("NAW!")

    @property
    def percenta(self):
        return self._percenta

    @percenta.setter
    def percenta(self, hodnota):
        if 0 <= hodnota <= 100:
            self._percenta = hodnota
        else:
            raise ValueError("Naw.")

    def vybij(self, hodnota):
        if self._percenta - hodnota > 0:
            self._percenta -= hodnota
        else:
            self._percenta = 0

    def nabij(self, hodnota):
        if self._percenta + hodnota < 100:
            self._percenta += hodnota
        else:
            self._percenta = 100

    def je_nizka(self):
        if self._percenta < 20:
            return True


# Overenie

b = Bateria(70)
b.vybij(55)
print(b.percenta, b.je_nizka())
b.nabij(200)
print(b.percenta)
try:
    b.percenta = -5
except ValueError:
    print("Neplatna hodnota")
