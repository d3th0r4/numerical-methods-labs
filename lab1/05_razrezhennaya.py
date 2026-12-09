from time import perf_counter
from methods import count_sp_naive, count_sp_fastpow, count_sp_iter, condition

for a,b,c in [(0,7,0), (1,500,1), (3,1000,9), (2,100000,1)]:
    print(a,b,c, count_sp_naive(a,b,c), count_sp_fastpow(a,b,c), count_sp_iter(a,b,c))

for method in [count_sp_naive, count_sp_fastpow, count_sp_iter]:
    last_b = 0
    for b in [10**3, 10**5, 10**7, 10**9, 10**12, 10**15]:
        if last_b > 0 and method != count_sp_fastpow:
            forecast = seconds * b / last_b
            if forecast > 60:
                print(method.__name__, b, "не выполнять, оценка:", forecast, "с")
                continue
        start = perf_counter()
        method(2, b, 1)
        seconds = perf_counter() - start
        last_b = b
        print(method.__name__, b, "замер:", seconds, "с")

for b in [10**6, 10**9, 10**12]:
    print(b, "κ =", condition(2,b,1,count_sp_fastpow))
print("Контрпример при a=1:", count_sp_fastpow(1,10**12,1))
