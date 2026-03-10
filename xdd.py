import tkinter as tk
from tkinter import messagebox


def sprawdz_logowanie():
    wpisane_haslo = entry_haslo.get()

    try:
        with open("haslo.txt", "r", encoding="utf-8") as plik:
            zapisane_haslo = plik.read().strip()

        if wpisane_haslo == zapisane_haslo:
            messagebox.showinfo("Logowanie", "Zalogowano poprawnie")
        else:
            messagebox.showerror("Logowanie", "Niepoprawne hasło")

    except FileNotFoundError:
        messagebox.showerror("Błąd", "Nie znaleziono pliku haslo.txt")


okno = tk.Tk()
okno.title("Login")
okno.geometry("300x150")
okno.resizable(False, False)

label_haslo = tk.Label(okno, text="Podaj hasło:")
label_haslo.pack(pady=10)

entry_haslo = tk.Entry(okno, show="*")
entry_haslo.pack(pady=5)

btn_login = tk.Button(okno, text="Zaloguj", command=sprawdz_logowanie)
btn_login.pack(pady=15)

okno.mainloop(
