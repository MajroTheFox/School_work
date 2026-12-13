# 11  Knižnica a vypožičané knihy

class Kniha:
    def __init__(self, nazov, pozicana = False):
        self.nazov = nazov
        self.pozicana = pozicana

    def vypozicaj(self):
        if self.pozicana:
            self.pozicana = False
        else:
            self.pozicana = True
        return self.pozicana

class Kniznica:
    def __init__(self, zoznam):
        self.zoznam = zoznam

    def volne(self):
        self.pomocna_premena = 0
        for i in range(len(self.zoznam)):
            if not self.zoznam[i].pozicana:
                self.pomocna_premena += 1
        return self.pomocna_premena


# Overenie

a = Kniha('A')
b = Kniha('B')
k = Kniznica([a, b])
print(k.volne())
print(a.vypozicaj(), a.vypozicaj())
print(k.volne())
