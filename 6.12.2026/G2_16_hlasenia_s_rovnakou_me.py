# 16  Hlásenia s rovnakou metódou

class EmailSprava:
    def __init__(self, text):
        self.text = text

    def zobraz(self):
        return 'EMAIL: ' + self.text

class SmsSprava:
    def __init__(self, text):
        self.text = text

    def zobraz(self):
        return  'SMS: ' + self.text


# Overenie

spravy = [EmailSprava('Ahoj'), SmsSprava('Pridem')]
for sprava in spravy:
    print(sprava.zobraz())
