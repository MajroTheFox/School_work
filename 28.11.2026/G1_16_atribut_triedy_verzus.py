#16  Atribút triedy verzus atribút objektu
class Robot:
    vyrobca = "RoboLab"
    def __init__(self, meno):
        self.meno = meno

a = Robot('A')
b = Robot('B')
Robot.vyrobca = 'TechLab'
print(a.vyrobca, b.vyrobca)
a.vyrobca = 'Vlastny'
print(a.vyrobca, b.vyrobca)
