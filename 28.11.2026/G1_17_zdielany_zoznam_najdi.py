#17  Zdieľaný zoznam – nájdi chybu
class Poznamky:
    def __init__(self):
        self.zaznamy = []
    def pridaj(self, text):
        self.zaznamy.append(text)

a = Poznamky()
b = Poznamky()
a.pridaj('Ahoj')
print(a.zaznamy)
print(b.zaznamy)
