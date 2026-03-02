import math

def read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Podaj liczbę (np. 12.5).")

def pole_kola():
    r = read_float("Podaj promień r: ")
    if r < 0:
        print("Promień nie może być ujemny.")
        return
    p = math.pi * r * r
    print(f"Pole koła: {p:.4f}")

def pole_trojkata():
    a = read_float("Podaj podstawę a: ")
    h = read_float("Podaj wysokość h: ")
    if a <= 0 or h <= 0:
        print("a i h muszą być > 0.")
        return
    p = (a * h) / 2
    print(f"Pole trójkąta: {p:.4f}")

def pitagoras():
    a = read_float("Podaj przyprostokątną a: ")
    b = read_float("Podaj przyprostokątną b: ")
    if a <= 0 or b <= 0:
        print("a i b muszą być > 0.")
        return
    c = math.sqrt(a*a + b*b)
    print(f"Przeciwprostokątna c: {c:.4f}")

def rownanie_kwadratowe():
    a = read_float("Podaj a: ")
    b = read_float("Podaj b: ")
    c = read_float("Podaj c: ")

    if a == 0:
        # to nie jest kwadratowe, tylko liniowe: bx + c = 0
        if b == 0:
            if c == 0:
                print("Nieskończenie wiele rozwiązań (0 = 0).")
            else:
                print("Brak rozwiązań (sprzeczność).")
        else:
            x = -c / b
            print(f"Równanie liniowe, x = {x:.4f}")
        return

    delta = b*b - 4*a*c
    print(f"Delta = {delta:.4f}")

    if delta < 0:
        print("Brak rozwiązań rzeczywistych.")
    elif delta == 0:
        x = -b / (2*a)
        print(f"Jedno rozwiązanie: x = {x:.4f}")
    else:
        sqrt_d = math.sqrt(delta)
        x1 = (-b - sqrt_d) / (2*a)
        x2 = (-b + sqrt_d) / (2*a)
        print(f"Dwa rozwiązania: x1 = {x1:.4f}, x2 = {x2:.4f}")

def bmi():
    masa = read_float("Podaj masę (kg): ")
    wzrost = read_float("Podaj wzrost (m): ")

    if masa <= 0 or wzrost <= 0:
        print("Masa i wzrost muszą być > 0.")
        return

    wynik = masa / (wzrost * wzrost)
    print(f"BMI = {wynik:.2f}")

    # if/elif/else – klasyfikacja
    if wynik < 18.5:
        print("Kategoria: niedowaga")
    elif wynik < 25:
        print("Kategoria: norma")
    elif wynik < 30:
        print("Kategoria: nadwaga")
    else:
        print("Kategoria: otyłość")

def main():
    while True:
        print("\n=== Kalkulator wzorów ===")
        print("1) Pole koła (pi*r^2)")
        print("2) Pole trójkąta (a*h/2)")
        print("3) Pitagoras (c = sqrt(a^2 + b^2))")
        print("4) Równanie kwadratowe (ax^2 + bx + c = 0) + delta")
        print("5) BMI + kategorie (if/else)")
        print("0) Wyjście")

        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            pole_kola()
        elif wybor == "2":
            pole_trojkata()
        elif wybor == "3":
            pitagoras()
        elif wybor == "4":
            rownanie_kwadratowe()
        elif wybor == "5":
            bmi()
        elif wybor == "0":
            print("Nara!")
            break
        else:
            print("Nie ma takiej opcji.")

if __name__ == "__main__":
    main()
