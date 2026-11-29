#10  Svetlá v škole
class Svetlo:
    def __init__(self, miestnost, vykon_w):
        self.miestnost = miestnost
        self.vykon_w = vykon_w
        self.stav = "vypnute"
    def zapni(self):
        self.stav = "zapnute"
    def vypni(self):
        self.stav = "vypnute"
    def prepni(self):
        if self.stav == "zapnute":
            self.stav = "vypnute"
        else:
            self.stav = "zapnute"
    def popis(self):
        return f"{self.miestnost}: {self.stav} ({self.vykon_w} W)"

a = Svetlo("Chodba", 18)
b = Svetlo("Ucebna", 12)
a.zapni()
print(a.popis())
print(b.popis())
b.prepni()
a.vypni()
print(a.popis())
print(b.popis())
