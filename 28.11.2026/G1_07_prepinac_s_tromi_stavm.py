#07  Prepínač s tromi stavmi
class Ventilator:
    def __init__(self):
        self.stupen = 0
    def pridaj(self):
        if self.stupen < 3:
            self.stupen += 1
    def uber(self):
        if self.stupen > 0:
            self.stupen -= 1
    def stav(self):
        return self.stupen

v = Ventilator()
v.pridaj(); v.pridaj(); v.pridaj(); v.pridaj()
print(v.stav())
v.uber(); v.uber()
print(v.stav())
