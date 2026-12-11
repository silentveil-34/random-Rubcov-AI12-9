import statistics
time = [57, 87, 49, 78, 68, 103, 64, 56, 70, 62, 109, 59, 56, 71]
def time_tocollege(times):
    srednee = statistics.mean(times)
    median = statistics.median(times)

    print(f"Среднее время дороги: {srednee} мин.")
    print(f"Медианное время дороги: {median} мин.")

time_tocollege(time)


#среднее значение скакнуло изза нескольких высоких значений  в связи с пробками или другими обстоятельствами,медианное отображает лучше