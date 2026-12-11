import tkinter as tk

def click(): button_label.config(text="Нажато")

window = tk.Tk()
window.title("07.12.2026")
window.geometry("400x300")
window.config(background="#E0F7FA")

label2 = tk.Label(window, text="Рубцов Никита, группа ИИ 12/9",
                   background="#0277BD",
                   foreground="white",
                   font=("Arial", 26, "bold"),
                   padx=60,
                   pady=20)
label2.pack(pady=20)

button_label = tk.Label(window, text="Текст", font=("Arial", 26))
button_label.pack()

button = tk.Button(window, text="Нажми на меня",
                   font=("Arial", 26),
                   command=click)  
button.pack()

def reset_label():
    button_label.config(text="Текст")

reset_button = tk.Button(window, text="Сбросить",
                         font=("Arial", 26, "bold"),
                         command=reset_label
                         )

reset_button.pack()

window.mainloop()