# 04  Počítadlo s hornou hranicou

class LimitPocitadlo:
    def __init__(self, maximum):
        self._stav = 0
        self._maximum = maximum

    @property
    def stav(self):
        return self._stav

    def pridaj(self, hodnota):
        if hodnota < 0:
            raise ValueError("Naw.")
        elif not self._stav + hodnota > self._maximum:
            self._stav += hodnota
        else:
            self._stav = self._maximum


# Overenie

p = LimitPocitadlo(5)
p.pridaj(3)
p.pridaj(10)
print(p.stav)
try:
    p.pridaj(-1)
except ValueError:
    print('Zaporna hodnota')
