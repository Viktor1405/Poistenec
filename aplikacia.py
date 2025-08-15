from evidencia import EvidenciaPoistenych

class Aplikacia:
    def __init__(self):
        self.evidencia = EvidenciaPoistenych()

    def spusti(self):
        while True:
            print("\n--- Evidencia poistencov ---")
            print("1. Pridať poistenca")
            print("2. Zobraziť všetkých poistencov")
            print("3. Vyhľadať poistenca")
            print("4. Ukončiť")
            volba = input("Vyber možnosť: ")

            if volba == "1":
                self.zadaj_poistenca()
            elif volba == "2":
                self.evidencia.zobraz_vsetkych()
            elif volba == "3":
                self.vyhladaj_poistenca()
            elif volba == "4":
                print("Ukončujem program.")
                break
            else:
                print("Neplatná voľba, skús znova.")

    def zadaj_poistenca(self):
        meno = self.ziskaj_neprazdny_text("Zadaj meno: ")
        priezvisko = self.ziskaj_neprazdny_text("Zadaj priezvisko: ")
        vek = self.ziskaj_vek("Zadaj vek: ")
        telefon = input("Zadaj telefónne číslo: ")
        self.evidencia.pridaj_poistenca(meno, priezvisko, vek, telefon)
        print("Poistenec bol pridaný.")

    def vyhladaj_poistenca(self):
        meno = self.ziskaj_neprazdny_text("Zadaj meno: ")
        priezvisko = self.ziskaj_neprazdny_text("Zadaj priezvisko: ")
        self.evidencia.vyhladaj_poistenca(meno, priezvisko)

    def ziskaj_neprazdny_text(self, vyzva):
        while True:
            hodnota = input(vyzva).strip()
            if hodnota:
                return hodnota
            print("Toto pole nesmie byť prázdne.")

    def ziskaj_vek(self, vyzva):
        while True:
            try:
                vek = int(input(vyzva))
                if vek > 0:
                    return vek
                else:
                    print("Vek musí byť kladné číslo.")
            except ValueError:
                print("Zadaj platné číslo.")

# Spustenie aplikácie
if __name__ == "__main__":
    app = Aplikacia()
    app.spusti()
