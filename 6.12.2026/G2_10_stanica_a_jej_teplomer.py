# 10  Stanica a jej teplomery

class Teplomer:
    def __init__(self, teplota):
        self.teplota = teplota

class Stanica:
    def __init__(self, zoznam):
        self.zoznam = list(zoznam)

    def maximum(self):
        if len(self.zoznam) > 0:
            self.m = 0
            for i in range(len(self.zoznam)):
                if self.zoznam[i].teplota > self.m:
                    self.m = self.zoznam[i].teplota
        else:
            self.m = None
        return self.m


# Overenie

a = Teplomer(19)
b = Teplomer(24)
s = Stanica([a, b])
print(s.maximum())
a.teplota = 30
print(s.maximum())
print(Stanica([]).maximum())
