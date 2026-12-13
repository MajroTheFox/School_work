# 05  Účet s čitateľnou vlastnosťou

class SporiaciUcet:
    def __init__(self, pociatocna_hodnota):
        self._zostatok = pociatocna_hodnota

    @property
    def zostatok(self):
        return self._zostatok

    def vloz(self, suma):
        if suma > 0:
            self._zostatok += suma

    def vyber(self, suma):
        if self._zostatok - suma >= 0:
            self._zostatok -= suma
        else:
            raise ValueError("Naw.")

    @property
    def je_v_pluse(self):
        if self._zostatok > 0:
            return True


# Overenie

u = SporiaciUcet(10)
u.vloz(5)
print(u.zostatok, u.je_v_pluse)
try:
    u.vyber(30)
except ValueError:
    print('Nedostatocny zostatok')
print(u.zostatok)
