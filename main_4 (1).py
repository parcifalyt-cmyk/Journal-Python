import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import json
import os

IMYA_FAILA = "dnevnik_dannye.json"


class ElektronniyDnevnik:
    def __init__(self, okno):
        self.okno = okno
        self.okno.title("Электронный дневник")
        self.okno.geometry("820x520")
        self.okno.resizable(False, False)

        self.zapisi = []

        self.sdelat_interfeis()
        self.zagruzit_iz_faila()

    def sdelat_interfeis(self):
        verhniy_blok = tk.Frame(self.okno, padx=10, pady=10)
        verhniy_blok.pack(fill="x")

        tk.Label(verhniy_blok, text="Predmet:", font=("Arial", 11)).grid(row=0, column=0, sticky="w")
        self.vvod_predmet = tk.Entry(verhniy_blok, width=22, font=("Arial", 11))
        self.vvod_predmet.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(verhniy_blok, text="Data:", font=("Arial", 11)).grid(row=0, column=2, sticky="w")
        self.vvod_data = tk.Entry(verhniy_blok, width=15, font=("Arial", 11))
        self.vvod_data.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(verhniy_blok, text="Ocenka:", font=("Arial", 11)).grid(row=0, column=4, sticky="w")
        self.vvod_ocenka = tk.Entry(verhniy_blok, width=10, font=("Arial", 11))
        self.vvod_ocenka.grid(row=0, column=5, padx=5, pady=5)

        tk.Label(verhniy_blok, text="Kommentariy:", font=("Arial", 11)).grid(row=1, column=0, sticky="w")
        self.vvod_komment = tk.Entry(verhniy_blok, width=55, font=("Arial", 11))
        self.vvod_komment.grid(row=1, column=1, columnspan=5, padx=5, pady=5, sticky="w")

        knopki_blok = tk.Frame(self.okno, padx=10, pady=5)
        knopki_blok.pack(fill="x")

        tk.Button(knopki_blok, text="Dobavit zapis", width=18, command=self.dobavit_zapis).grid(row=0, column=0, padx=5)
        tk.Button(knopki_blok, text="Udalit zapis", width=18, command=self.udalit_zapis).grid(row=0, column=1, padx=5)
        tk.Button(knopki_blok, text="Ochistit polya", width=18, command=self.ochistit_polya).grid(row=0, column=2, padx=5)
        tk.Button(knopki_blok, text="Sohranit", width=18, command=self.sohranit_v_fail).grid(row=0, column=3, padx=5)
        tk.Button(knopki_blok, text="Sredniy ball", width=18, command=self.pokazat_sredniy_ball).grid(row=0, column=4, padx=5)

        tablitsa_blok = tk.Frame(self.okno, padx=10, pady=10)
        tablitsa_blok.pack(fill="both", expand=True)

        kolonki = ("predmet", "data", "ocenka", "komment")
        self.tablitsa = ttk.Treeview(tablitsa_blok, columns=kolonki, show="headings", height=15)

        self.tablitsa.heading("predmet", text="Предмет")
        self.tablitsa.heading("data", text="Дата")
        self.tablitsa.heading("ocenka", text="Оценка")
        self.tablitsa.heading("komment", text="Комментарий")

        self.tablitsa.column("predmet", width=170)
        self.tablitsa.column("data", width=110)
        self.tablitsa.column("ocenka", width=80, anchor="center")
        self.tablitsa.column("komment", width=420)

        self.tablitsa.pack(side="left", fill="both", expand=True)
        self.tablitsa.bind("<<TreeviewSelect>>", self.vybrat_zapis)

        skroll = ttk.Scrollbar(tablitsa_blok, orient="vertical", command=self.tablitsa.yview)
        self.tablitsa.configure(yscrollcommand=skroll.set)
        skroll.pack(side="right", fill="y")

    def dobavit_zapis(self):
        predmet = self.vvod_predmet.get().strip()
        data = self.vvod_data.get().strip()
        ocenka = self.vvod_ocenka.get().strip()
        komment = self.vvod_komment.get().strip()

        if predmet == "" or data == "" or ocenka == "":
            messagebox.showwarning("Ошибка", "Заполните предмет, дату и оценку")
            return

        if not ocenka.isdigit():
            messagebox.showwarning("Ошибка", "Оценка должна быть числом")
            return

        zapis = {
            "predmet": predmet,
            "data": data,
            "ocenka": int(ocenka),
            "komment": komment
        }

        self.zapisi.append(zapis)
        self.obnovit_tablitsu()
        self.ochistit_polya()

    def udalit_zapis(self):
        vibrannoe = self.tablitsa.selection()
        if not vibrannoe:
            messagebox.showwarning("Ошибка", "Сначала выберите запись")
            return

        index = self.tablitsa.index(vibrannoe[0])
        del self.zapisi[index]
        self.obnovit_tablitsu()
        self.ochistit_polya()

    def vybrat_zapis(self, sobytie):
        vibrannoe = self.tablitsa.selection()
        if not vibrannoe:
            return

        index = self.tablitsa.index(vibrannoe[0])
        zapis = self.zapisi[index]

        self.ochistit_polya()
        self.vvod_predmet.insert(0, zapis["predmet"])
        self.vvod_data.insert(0, zapis["data"])
        self.vvod_ocenka.insert(0, str(zapis["ocenka"]))
        self.vvod_komment.insert(0, zapis["komment"])

    def ochistit_polya(self):
        self.vvod_predmet.delete(0, tk.END)
        self.vvod_data.delete(0, tk.END)
        self.vvod_ocenka.delete(0, tk.END)
        self.vvod_komment.delete(0, tk.END)

    def obnovit_tablitsu(self):
        for stroka in self.tablitsa.get_children():
            self.tablitsa.delete(stroka)

        for zapis in self.zapisi:
            self.tablitsa.insert("", tk.END, values=(
                zapis["predmet"],
                zapis["data"],
                zapis["ocenka"],
                zapis["komment"]
            ))

    def sohranit_v_fail(self):
        try:
            with open(IMYA_FAILA, "w", encoding="utf-8") as fail:
                json.dump(self.zapisi, fail, ensure_ascii=False, indent=4)
            messagebox.showinfo("Успех", "Данные сохранены")
        except Exception as oshibka:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{oshibka}")

    def zagruzit_iz_faila(self):
        if os.path.exists(IMYA_FAILA):
            try:
                with open(IMYA_FAILA, "r", encoding="utf-8") as fail:
                    self.zapisi = json.load(fail)
                self.obnovit_tablitsu()
            except:
                self.zapisi = []

    def pokazat_sredniy_ball(self):
        if not self.zapisi:
            messagebox.showinfo("Средний балл", "Записей пока нет")
            return

        summa = 0
        kolvo = 0

        for zapis in self.zapisi:
            if isinstance(zapis["ocenka"], int):
                summa += zapis["ocenka"]
                kolvo += 1

        if kolvo == 0:
            messagebox.showinfo("Средний балл", "Нет оценок для подсчета")
            return

        sredniy = round(summa / kolvo, 2)
        messagebox.showinfo("Средний балл", f"Средний балл: {sredniy}")


if __name__ == "__main__":
    okno = tk.Tk()
    programma = ElektronniyDnevnik(okno)
    okno.mainloop()