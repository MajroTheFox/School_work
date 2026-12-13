# 19  Overenie typu a bezpečné prepisovanie

class Zariadenie:
    def __init__(self, nazov):
        self.nazov = nazov

    def opis(self):
        return self.nazov

class Merac(Zariadenie):
    def __init__(self, nazov, jednotka):
        super().__init__(nazov)
        self.jednotka = jednotka

    def opis(self):

        return f"{super().opis()} ({self.jednotka})"

    def ma_jednotku(self):
        return True


# Overenie

z = Zariadenie('Zdroj')
m = Merac('Tlakomer', 'kPa')
print(z.opis())
print(m.opis(), m.ma_jednotku())
print(isinstance(m, Zariadenie))
