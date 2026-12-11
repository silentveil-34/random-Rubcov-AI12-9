import random
import tkinter as tk

window = tk.Tk()
window.title("Random project")
window.geometry("800x600")

colors = ["black", "white", "blue", "red", "yellow"]
light = ["white", "yellow"]

label = tk.Label(window, text="Текст",
                 font=("Arial", 26),
                 background="black",
                 foreground="white")
label.pack(padx=26, pady=26)

def смена_фона(color):
    window.config(background=color)
    label.config(background=color,
                 foreground="black" if color in light else "white")

def сброс():
    смена_фона("black")
    label.config(text="Текст")
    print("Сброс")

def нажать():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")

def рандомайзер():
    number = random.randint(1, 200)
    color = random.choice(colors)
    смена_фона(color)
    label.config(text=f"Случайное число: {number}")
    print(f"Число: {number}, цвет: {color}")

for text, action in [("Нажать", нажать),
                     ("Сброс", сброс),
                     ("Рандомайзер", рандомайзер)]:
    tk.Button(window, text=text,
              font=("Arial", 14),
              command=action).pack(pady=5)

window.mainloop()