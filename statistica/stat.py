import statistics
temp = [-8, -10, 0, 4, -8, -7, 1]
print("Средняя температура", statistics.mean(temp))
print("Медианная температура", statistics.median(temp))
print("Самая частая температура", statistics.mode(temp))