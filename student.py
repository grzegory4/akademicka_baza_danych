class Student:
    def __init__(self, imie, nazwisko, adres, numer_indeksu, pesel, plec):
        self.imie = imie
        self.nazwisko = nazwisko
        self.adres = adres
        self.numer_indeksu = numer_indeksu
        self.pesel = pesel
        self.plec = plec

    def __str__(self):
        return f"{self.imie} {self.nazwisko}, {self.adres}, {self.numer_indeksu}, {self.pesel}, {self.plec}"