# 01  Teplota nemôže byť ľubovoľná-

class Termostat:
  def __init__(self, teplota):
    self.teplota = teplota

  @property
  def teplota(self):
    return self._teplota

  @teplota.setter
  def teplota(self, hodnota):
    if not 10 <= hodnota <= 30:
      raise ValueError("Pookie, to nie je od 10 do 30.")
    self._teplota = hodnota


# Overenie
t = Termostat(22)
t.teplota = 27
print(t.teplota)
try:
    t.teplota = 42
except ValueError:
    print('Mimo rozsahu')
print(t.teplota)
