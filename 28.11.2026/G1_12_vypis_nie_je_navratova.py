#12  Výpis nie je návratová hodnota
class Kalkulacka:
    def sucet(self, a, b):
        return a + b
    def ukaz_sucet(self, a, b):
        print("Súčet: ", a + b)

k = Kalkulacka()
print(k.sucet(3, 4) * 2)
vysledok = k.ukaz_sucet(3, 4)
print(vysledok is None)
