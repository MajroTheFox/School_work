#18  Plytká a hlboká kópia meraní
class MeraciaKniha:
    def __init__(self, skupiny):
        self.skupiny = skupiny

import copy
m = MeraciaKniha([[1], [2]])
a = copy.copy(m)
b = copy.deepcopy(m)
m.skupiny[0].append(9)
print(a.skupiny)
print(b.skupiny)
