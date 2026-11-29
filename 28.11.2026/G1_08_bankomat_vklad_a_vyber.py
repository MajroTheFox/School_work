#08  Bankomat – vklad a výber
class Ucet:
    def __init__(self, zostatok = 0):
        self.zostatok = zostatok
    def vloz(self, suma):
        self.zostatok += suma
    def vyber(self, suma):
        if self.zostatok - suma >= 0:
            self.zostatok -= suma
            return True
        else:
            return False
        
u = Ucet(50)
print(u.vyber(70), u.zostatok)
print(u.vyber(20), u.zostatok)
u.vloz(15)
print(u.zostatok)
