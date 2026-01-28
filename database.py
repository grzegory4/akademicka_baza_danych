import json
import re
from student import Student

#klasa bazy danych
class Database:
    def __init__(self, filename='students.json'):
        self.filename = filename
        self.students = []
        self.load()

    def add_student(self, student):
        self.students.append(student)
        self.save()

    def remove_student(self, numer_indeksu):
        self.students = [s for s in self.students if s.numer_indeksu != numer_indeksu]
        self.save()

    def find_by_nazwisko(self, nazwisko):
        return [s for s in self.students if s.nazwisko.lower() == nazwisko.lower()]

    def find_by_pesel(self, pesel):
        return [s for s in self.students if s.pesel == pesel]

    def sort_by_pesel(self):
        self.students.sort(key=lambda s: s.pesel)

    def sort_by_nazwisko(self):
        self.students.sort(key=lambda s: s.nazwisko)

    def save(self):
        with open(self.filename, 'w') as f:
            json.dump([s.__dict__ for s in self.students], f)

    def load(self):
        try:
            with open(self.filename, 'r') as f:
                self.students = [Student(**data) for data in json.load(f)]
        except FileNotFoundError:
            self.students = []

    @staticmethod
    def validate_pesel(pesel, plec):
        if len(pesel) != 11 or not pesel.isdigit():
            return False

        # walidacja pesela
        weights = [1, 3, 7, 9, 1, 3, 7, 9, 1, 3]
        total = sum(int(pesel[i]) * weights[i] for i in range(10))
        control_digit = (10 - (total % 10)) % 10
        if control_digit != int(pesel[10]):
            return False

        # walidacja płci
        gender_digit = int(pesel[10])
        if (plec.lower() == 'k' and gender_digit % 2 == 0) or (plec.lower() == 'm' and gender_digit % 2 != 0):
            return False

        return True