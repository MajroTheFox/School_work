# 15  Druhy dopravy a čas jazdy

class Vozidlo:
    def __init__(self, rychlost_kmh):
        self.rychlost_kmh = rychlost_kmh

    def prejdi(self, hodiny):
        return self.rychlost_kmh * hodiny

class NakladneAuto(Vozidlo):
    def prejdi(self, hodiny):
        return self.rychlost_kmh * hodiny * 0.8

class OsobneAuto(Vozidlo):
    ...


# Overenie

a = OsobneAuto(100)
b = NakladneAuto(100)
print(a.prejdi(2))
print(b.prejdi(2))
