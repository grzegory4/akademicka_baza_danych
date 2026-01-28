from database import Database
from student import Student

def main():
    db = Database()

    while True:
        print("\n1. Dodaj studenta")
        print("2. Wyświetl wszystkich studentów")
        print("3. Wyszukaj studenta według nazwiska")
        print("4. Wyszukaj studenta według PESEL")
        print("5. Sortuj według PESEL")
        print("6. Sortuj według nazwiska")
        print("7. Usuń studenta")
        print("8. Wyjdź")

        choice = input("Wybierz opcję: ")

        if choice == '1':
            imie = input("Imię: ")
            nazwisko = input("Nazwisko: ")
            adres = input("Adres: ")
            while True:
                numer_indeksu = input("Numer indeksu: ")
                if numer_indeksu.isdigit():
                    break
                else:
                    print("Niepoprawny numer indeksu. Wprowadź liczbę.")
            pesel = input("Numer PESEL: ")
            plec = input("Płeć (k\m): ")

            if Database.validate_pesel(pesel, plec):
                student = Student(imie, nazwisko, adres, numer_indeksu, pesel, plec)
                db.add_student(student)
                print("Student dodany.")
            else:
                print("Niepoprawny numer PESEL.")

        elif choice == '2':
            for student in db.students:
                print(student)

        elif choice == '3':
            nazwisko = input("Podaj nazwisko: ")
            results = db.find_by_nazwisko(nazwisko)
            for student in results:
                print (student)

        elif choice == '4':
            pesel = input("Podaj numer PESEL: ")
            results = db.find_by_pesel(pesel)
            for student in results:
                print(student)

        elif choice == '5':
            db.sort_by_pesel()
            print("Baza danych posortowana według numeru PESEL.")

        elif choice == '6':
            db.sort_by_nazwisko()
            print("Baza danych posortowana według nazwiska.")

        elif choice == '7':
            while True:
                numer_indeksu = input("Podaj numer indeksu studenta do usunięcia: ")
                if numer_indeksu.isdigit():
                    break
                else:
                    print("Niepoprawny numer indeksu. Spróbuj ponownie.")
            db.remove_student(numer_indeksu)
            print("Student usunięty.")

        elif choice == '8':
            print("Zamykam aplikację.")
            break

        else:
            print("Niepoprawny wybór, spróbuj ponownie.")

if __name__ == "__main__":
    main()