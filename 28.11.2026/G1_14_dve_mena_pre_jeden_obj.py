#14  Dve mená pre jeden objekt
class Krabica:
    def __init__(self, pocet):
        self.pocet = pocet
    def pridaj(self, kolko):
        self.pocet += kolko
        
a = Krabica(4)
b = a
b.pridaj(3)
print(a.pocet, b.pocet)
print(a is b)
