# 17  Dedičnosť a rozšírenie metódy

class Dokument:
    def __init__(self, nazov):
        self.nazov = nazov

    def popis(self):
        return 'Dokument: ' + self.nazov

class PDFDokument(Dokument):
    def __init__(self, nazov, pocet_stran):
        super().__init__(nazov)
        self.pocet_stran = pocet_stran

    def popis(self):
        super().popis()
        return "Dokument: " + self.nazov + " (" + str(self.pocet_stran) + " stran)"


# Overenie

d = Dokument('Sprava')
p = PDFDokument('Navod', 12)
print(d.popis())
print(p.popis())
