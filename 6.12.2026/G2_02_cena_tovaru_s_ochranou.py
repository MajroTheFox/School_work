# 02  Cena tovaru s ochranou zápisu

class Tovar:
    def __init__(self, nazov, cena):
        self.nazov = nazov
        self._cena = cena

    @property
    def cena(self):
        return self._cena

    @cena.setter
    def cena(self, hodnota):
        if not hodnota > 0:
            raise ValueError("Nah, bro, cena musí byť viac ako 0.")
        else:
            self._cena = hodnota

    @property
    def cena_s_dph(self):
        return self._cena * 1.2


# Overenie

t = Tovar('Monitor', 100)
print(t.cena, t.cena_s_dph)
t.cena = 50
print(t.cena_s_dph)
try:
    t.cena = 0
except ValueError:
    print('Zla cena')