class Poistenec:
    def __init__(self, meno: str, priezvisko: str, vek: int, telefon: str):
        self.meno = meno
        self.priezvisko = priezvisko
        self.vek = vek
        self.telefon = telefon

    def __str__(self):
        return f"{self.meno} {self.priezvisko}, vek: {self.vek}, tel.: {self.telefon}"
