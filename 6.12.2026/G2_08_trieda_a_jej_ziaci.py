# 08  Trieda a jej žiaci

class ZiackaKarta:
    def __init__(self, meno, body):
        self.meno = meno
        self.body = body

class Trieda:
    def __init__(self, nazov):
        self.nazov = nazov
        self.karty = []

    def pridaj(self, karta):
        self.karty.append(karta)

    def priemer(self):
        self.sucet = 0
        if len(self.karty) > 0:
            for i in range(len(self.karty)):
                self.sucet += self.karty[i].body
            return self.sucet / len(self.karty)
        else:
            return 0


# Overenie

t = Trieda('4ELK')
t.pridaj(ZiackaKarta('Eva', 10))
t.pridaj(ZiackaKarta('Jan', 20))
print(t.priemer())
print(Trieda('Iná').priemer())
