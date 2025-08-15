from poistenec import Poistenec

class EvidenciaPoistenych:
    def __init__(self):
        self.poistenci = []

    def pridaj_poistenca(self, meno, priezvisko, vek, telefon):
        poistenec = Poistenec(meno, priezvisko, vek, telefon)
        self.poistenci.append(poistenec)

    def zobraz_vsetkych(self):
        if not self.poistenci:
            print("Zatiaľ nie sú evidovaní žiadni poistenci.")
        else:
            for p in self.poistenci:
                print(p)

    def vyhladaj_poistenca(self, meno, priezvisko):
        najdene = [p for p in self.poistenci if p.meno.lower() == meno.lower() and p.priezvisko.lower() == priezvisko.lower()]
        if najdene:
            for p in najdene:
                print(p)
        else:
            print("Poistenec nebol nájdený.")
