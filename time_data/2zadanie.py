import statistics
time = [3.8, 7.5, 6.9, 8.3, 5.5, 2.8, 9.8]
mean_time = statistics.mean(time)
print("Среднее кол-во часов сна", statistics.mean(time))
if 7 <= mean_time <= 9:
    print("Сон в достатке")
else:
    print("Сна недостаточно")
print("Дисперсия сна", statistics.variance(time))
