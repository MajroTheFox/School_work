# 03  Kredit na čipovej karte

class CipovaKarta:
    def __init__(self):
        self._kredit = 0

    @property
    def kredit(self):
        return self._kredit
    
    def dobi(self, suma):
        if not suma > 0:
            raise ValueError("To nebolo viac ako 0.")
        else:
            self._kredit += suma

    def zaplat(self, suma):
        if not self._kredit - suma > 0:
            return False
        else:
            self._kredit -= suma
            return True


# Overenie

k = CipovaKarta()
k.dobi(20)
print(k.zaplat(6), k.kredit)
print(k.zaplat(30), k.kredit)
