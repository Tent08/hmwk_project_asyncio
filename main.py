import os
import asyncio
from tkinter import Tk, messagebox, filedialog
from tkinter.ttk import Frame, Label, Entry, Button, Style
import tkinter as tk
import tkinter.font as tkfont

def choose_dir(text_widget):
     file_path = filedialog.askdirectory(title="Виберіть папку")
     text_widget.delete(0, tk.END)
     text_widget.insert(0, file_path)

async def find_text_main(file_path: str, text_to_find: str):
    global result_list
    with open(file_path, "r", encoding="utf-8") as file:
        file_text = file.read()
        # await asyncio.sleep(1)
        if text_to_find in file_text:
            result_list.append(file_path)

def find_text(opened_dir_path: str, text_to_find: str):
    result_list.clear()
    for included_element_name in os.listdir(opened_dir_path):
        included_element_path = os.path.join(opened_dir_path, included_element_name)
        if os.path.isfile(included_element_path):# Якщо елемент є файлом
            asyncio.run(find_text_main(included_element_path, text_to_find))
    messagebox.showinfo("Success", "Успіх (мабуть)")
    print(result_list)
    with open("Result.txt", "w") as file:
        for i in result_list:
            file.write(i + "; ")


if __name__ == "__main__":
    result_list = []
    # Вікно
    root = Tk()
    root.title("Asyncio")
    root.resizable(True, True)
    # Рамка всередині вікна
    frame = Frame(root, padding=12)
    frame.pack(fill="both", expand=True)
    # --------------------------------------------------------------------
    # Шрифт
    FONT = tkfont.Font(family="Segoe UI", size=12)
    style = Style()
    style.configure("TButton", font=FONT)
    style.configure("TLabel", font=FONT)
    # --------------------------------------------------------------------
    # Текстове поле 1
    entry1 = Entry(frame, width=60, font=FONT)
    entry1.grid(row=1, column=0, sticky="w", padx=(0, 6))
    # Кнопка Папки
    btn1 = Button(frame, text="Вибрати Папку ", command=lambda: choose_dir(entry1))
    btn1.grid(row=2, column=0, sticky="n")
    # Підпис
    label1 = Label(frame, text="Введіть текст:")
    label1.grid(row=4, column=0, sticky="w", pady=(0, 6))
    # Текстове поле 2
    entry2 = Entry(frame, width=60, font=FONT)
    entry2.grid(row=5, column=0, sticky="w", padx=(0, 6))
    # --------------------------------------------------------------------
    # Кнопка Пошуку
    btn2 = Button(frame, text="Пошук", command=lambda: find_text(entry1.get(), entry2.get()))
    btn2.grid(row=6, column=0, sticky="w", pady=(24, 0))
    # --------------------------------------------------------------------
    root.mainloop()