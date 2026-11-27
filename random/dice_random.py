import random

uron = 0
while True:
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    print(a, b)
    if a == 20 and b == 20:
        print("Критический удар! Дракон убит!")
    elif a == 1 and b == 1:
        print("Критическое поражение! Вы падаете в ловушку!")
    elif a + b == 40 or a + b == 3:
        print("Легендарный бросок!")
    else:
        print("Сумма броска:", a + b)
        print("Суммарный урон:", (a + b) * 2)
        uron = uron + (a + b) * 2
    print("Общий урон:", uron)
    x = input("Бросить еще? ")
    if x != "да":
        print("Вы завершили игру")
        break
    print("Итоговый урон: ", uron)