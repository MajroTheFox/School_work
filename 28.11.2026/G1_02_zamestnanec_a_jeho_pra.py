#02  Zamestnanec a jeho pracovisko
class Zamestnanec:
    def __init__(self, meno, pracovisko, mzda):
        self.mzda = mzda
    def tyzdenna_mzda(self, hodiny):
        return self.mzda * hodiny

a = Zamestnanec('Maja', 'Dielna', 10)
b = Zamestnanec('Tomas', 'Sklad', 12)
print(a.tyzdenna_mzda(8), b.tyzdenna_mzda(8))
a.mzda = 11
print(a.tyzdenna_mzda(8), b.tyzdenna_mzda(8))
