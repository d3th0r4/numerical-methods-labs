from time import perf_counter
from methods import count_naive, count_fastpow, count_iter

sizes = [100, 300, 1000, 3000, 10000]
times = {}
for method in [count_naive, count_fastpow, count_iter]:
    times[method] = []
    for b in sizes:
        start = perf_counter()
        method(2, b, 1)
        seconds = perf_counter() - start
        times[method].append(seconds)
        print(method.__name__, b, seconds, "с")

print("Отношение при 10000:", times[count_naive][-1] / times[count_iter][-1])
print("Прогноз для 100000:", times[count_naive][-1] * 100, "с")
from math import log
for method in times:
    print("Наклон", method.__name__, log(times[method][-1]/times[method][0])/log(100))
