import random

def game():
    target = random.randint(10, 99) 
    attempt = 0
    print("Компьютер загадал число от 10 до 99. Угадай!")

    while True:
        guess = int(input("Введи предположение: "))
        attempt = attempt + 1

        if guess == target:
            print("Ты угадал! Это число", target)
            print("Тебе понадобилось попыток:", attempt)
            break
        elif guess < target:
            print("ТЕПЛЕЕ")

        else:
            print("ХОЛОДНЕЕ")
game()