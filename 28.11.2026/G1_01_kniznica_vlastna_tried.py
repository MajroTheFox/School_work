#01  Knižnica – vlastná trieda knihy
class Kniha:
    def __init__(self, nazov, autor, rok):
        self.inf = f"{nazov} ({rok}) - {autor}"
    def informacia(self):
        return self.inf

a = Kniha('Duna', 'Herbert', 1965)
b = Kniha('Solaris', 'Lem', 1961)
print(a.informacia())
print(b.informacia())
