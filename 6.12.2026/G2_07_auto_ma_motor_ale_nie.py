# 07  Auto má motor, ale nie je motor

class Motor:
    def __init__(self, vykon):
        self.vykon_kw = vykon

class Auto:
    def __init__(self, znacka, motor):
        self.znacka = znacka
        self.motor = motor

    def vykon(self):
        return self.motor.vykon_kw

    def vymen_motor(self, novy_motor):
        self.motor = novy_motor


# Overenie

stary = Motor(75)
a = Auto('Skoda', stary)
print(a.vykon())
a.vymen_motor(Motor(110))
print(a.vykon(), stary.vykon_kw)
