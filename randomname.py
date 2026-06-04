import tkinter as tk
import random

okno = tk.Tk()
okno.title("Генератор имён")
okno.geometry("400x500")
okno.configure(bg="#f5f5f7")

imena = []  # сохранённые имена

# стили
bg = "#f5f5f7"
belyy = "#ffffff"
siniy = "#007aff"

# заголовок
zagolovok = tk.Label(okno, text="Генератор имён", font=("SF Pro Display", 24), bg=bg, fg="#1d1d1f")
zagolovok.pack(pady=(40, 20))

# поле с именем
tekushchee_imya = tk.StringVar()
tekushchee_imya.set("нажми Сгенерировать")
pole_imya = tk.Label(okno, textvariable=tekushchee_imya, font=("SF Pro Text", 20),
                     bg=belyy, fg="#1d1d1f", width=20, height=2, relief="flat")
pole_imya.pack(pady=20)

# генерация
def sgenerirovat():
    russkie_imena = ["Алексей", "Максим", "Дмитрий", "Анна", "Екатерина", "Мария", "Иван", "София", "Артём", "Полина"]
    russkie_familii = ["Иванов", "Петров", "Сидоров", "Кузнецова", "Смирнова", "Волков", "Морозова", "Новиков"]
    polnoe = f"{random.choice(russkie_imena)} {random.choice(russkie_familii)}"
    tekushchee_imya.set(polnoe)

knopka_gen = tk.Button(okno, text="Сгенерировать", command=sgenerirovat, font=("SF Pro Text", 14),
                       bg=siniy, fg=belyy, bd=0, padx=30, pady=10, cursor="hand2")
knopka_gen.pack(pady=10)

# сохранить
def sohranit():
    imya = tekushchee_imya.get()
    if imya and imya != "нажми Сгенерировать" and imya not in imena:
        imena.append(imya)
        obnovit_spisok()

knopka_save = tk.Button(okno, text="Сохранить", command=sohranit, font=("SF Pro Text", 14),
                        bg=belyy, fg=siniy, bd=1, padx=30, pady=10, cursor="hand2")
knopka_save.pack(pady=5)

# рамка для списка
ramka = tk.Frame(okno, bg=bg)
ramka.pack(fill=tk.BOTH, expand=True, padx=30, pady=(20, 10))

tk.Label(ramka, text="Сохранённые", font=("SF Pro Text", 11), bg=bg, fg="#86868b").pack(anchor="w")

# список сохранённых
spisok = tk.Listbox(ramka, font=("SF Pro Text", 13), bg=belyy, fg="#1d1d1f",
                    bd=0, highlightthickness=0, relief="flat", height=8)
spisok.pack(fill=tk.BOTH, expand=True, pady=(5, 0))

def obnovit_spisok():
    spisok.delete(0, tk.END)
    for i in imena:
        spisok.insert(tk.END, i)

# удалить
def udalit():
    vybor = spisok.curselection()
    if vybor:
        imena.pop(vybor[0])
        obnovit_spisok()

knopka_del = tk.Button(okno, text="Удалить", command=udalit, font=("SF Pro Text", 11),
                       bg=bg, fg="#86868b", bd=0, cursor="hand2")
knopka_del.pack(pady=(5, 20))

okno.mainloop()