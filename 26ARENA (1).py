import random
import tkinter as tk

history = []
choices = ["rock", "nojnici", "paper"]

window = tk.Tk()
window.title("Питон-Арена")
window.geometry("500x600")
window.config(bg="#112353")


def clear():
    for strogo in window.winfo_children():
        strogo.destroy()


def menu():
    clear()

    tk.Label(window,
        text="ИГРОВОЙ КЛУБ КАДР-АРЕНА",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#112353"
    ).pack(pady=20)

    tk.Button(
    window,
    text="Угадай число",
    font=("Arial", 12),
    width=28,
    command=guess_game
    ).pack(pady=6)

    tk.Button(
    window,
    text="Камень, ножницы, бумага",
    font=("Arial", 12),
    width=28,
    command=rps_game
    ).pack(pady=6)

    tk.Button(window,
        text="Математическая дуэль",
        font=("Arial", 12),
        width=28,
        command=math_game
    ).pack(pady=6)

    tk.Button(window,
        text="Статистика",
        font=("Arial", 12),
        width=28,
        command=stats
    ).pack(pady=6)

    tk.Button(window,
        text="Выход",
        font=("Arial", 12),
        width=28,
        command=window.destroy
    ).pack(pady=6)

def guess_game():
    clear()

    secret = random.randint(
        1,
        10
    )

    tk.Label(
        window,
        text="УГАДАЙ ЧИСЛО ОТ 1 ДО 10",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#112353"
    ).pack(pady=15)

    entry = tk.Entry(
        window,
        width=20,
        font=("Arial", 12)
    )
    entry.pack(pady=5)

    result = tk.Label(window,
        text="",
        font=("Arial", 11),
        fg="yellow",
        bg="#112353"
    )
    result.pack(
        pady=10
    )

    def check():
        text = entry.get()

        if text.isdigit():
            number = int(text
            )

            if number == secret:
                history.append(
                    ("Угадай число",10)
                )
                result.config(
                    text="Победа! +10")
            elif number < secret:
                result.config(
                    text="Больше")
            else:
                result.config(
                    text="Меньше")
        else:
            result.config(
                text="Введите число")

    tk.Button(
        window,
        text="Проверить",
        font=("Arial", 12),
        command=check
    ).pack(pady=5)

    tk.Button(
        window,
        text="В меню",
        font=("Arial", 12),
        command=menu
    ).pack(pady=15)

def rps_game():
    clear()

    tk.Label(
        window,
        text="КАМЕНЬ, НОЖНИЦЫ, БУМАГА",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#112353"
    ).pack(pady=15)

    result = tk.Label(window,
        text="Сделайте выбор",
        font=("Arial", 12),
        fg="yellow",
        bg="#112353"
    )
    result.pack(pady=15)

    def play(player):
        bot = random.choice(
            choices
        )

        if player == bot:
            history.append(
                ("КНБ",1)
            )
            result.config(
                text=f"Бот: {bot}. Ничья +1"
            )
        elif (player == "rock" and bot == "scissors") or (player == "scissors" and bot == "paper") or (player == "paper" and bot == "rock"):
            history.append(
                ("КНБ",3)
            )
            result.config(
                text=f"Бот: {bot}. Победа! +3"
            )
        else:
            history.append(
                ("КНБ",0)
            )
            result.config(
                text=f"Бот: {bot}. Проигрыш"
            )

    tk.Button(window,
        text="Камень",
        font=("Arial", 12),
        width=20,
        command=lambda: play("rock")
    ).pack(pady=5)

    tk.Button(window,
        text="Ножницы",
        font=("Arial", 12),
        width=20,
        command=lambda: play("scissors")
    ).pack(pady=5)

    tk.Button(
        window,
        text="Бумага",
        font=("Arial", 12),
        width=20,
        command=lambda: play("paper")
    ).pack(pady=5)

    tk.Button(
        window,
        text="В меню",
        font=("Arial", 12),
        command=menu
    ).pack(pady=15)

def math_game():
    clear()

    points = [0]
    number = [1]
    correct = [0]

    tk.Label(window,
        text="МАТЕМАТИЧЕСКАЯ ДУЭЛЬ",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#112353").pack(pady=15)

    task = tk.Label(window,
        text="",
        font=("Arial", 13),
        fg="white",
        bg="#112353"
    )
    task.pack(pady=10)

    entry = tk.Entry(window,
        width=20,
        font=("Arial", 12)
    )
    entry.pack(pady=5)

    result = tk.Label(window,
        text="",
        font=("Arial", 11),
        fg="yellow",
        bg="#112353"
    )
    result.pack(pady=10)

    def new_task():
        if number[0] > 5:
            history.append(
                ("Math" ,points[0])
            )
            task.config(
                text=f"Игра окончена. Очки: {points[0]}"
            )
            return

        a = random.randint(1,10)

        b = random.randint(1,10)

        op = random.choice(
            ["+","-","*"]
        )

        if op == "+":
            correct[0] = a + b
        elif op == "-":
            correct[0] = a - b
        else:
            correct[0] = a * b

        task.config(
            text=f"Пример {number[0]}/5: {a} {op} {b} = ?"
        )

        entry.delete(0,
        tk.END
        )

    def check():
        text = entry.get()

        if text.isdigit():
            num = int(
                text
            )

            if num == correct[0]:
                points[0] += 2
                result.config(
                    text="Верно! +2")
            else:
                result.config(
                    text=f"Неверно. Ответ: {correct[0]}")
        else:
            result.config(
                text="Введите число")

        number[0] += 1
        new_task()

    tk.Button(window,
        text="Ответить",
        font=("Arial", 12),
        command=check
    ).pack(pady=5)

    tk.Button(window,
        text="В меню",
        font=("Arial", 12),
        command=menu
    ).pack(pady=15)

    new_task()


def stats():
    clear()

    tk.Label(window,
        text="СТАТИСТИКА",
        font=("Arial", 14, "bold"),
        fg="white",
        bg="#112353"
    ).pack(pady=15)

    if len(history) == 0:
        tk.Label(window,
            text="Вы ещё не сыграли ни одной игры",
            font=("Arial", 12),
            fg="white",
            bg="#112353"
        ).pack(pady=10)
    else:
        total = 0

        for item in history:
            total = total + item[1]

        tk.Label(window,
            text=f"Всего очков: {total}",
            font=("Arial", 12),
            fg="white",
            bg="#112353").pack()

        for item in history:
            tk.Label(window,
                text=f"{item[0]}: {item[1]}",
                font=("Arial", 10),
                fg="white",
                bg="#112353"
            ).pack()

    tk.Button(
        window,
        text="В меню",
        font=("Arial", 12),
        command=menu
    ).pack(pady=15)


menu()
window.mainloop()


