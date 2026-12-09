from functions import f3
from methods import dichotomy, golden, fibonacci

for method in [dichotomy, golden, fibonacci]:
    if method == dichotomy:
        answer = method(f3, -2, 2, eps=0.00100000001, delta=0.001)
    else:
        answer = method(f3, -2, 2, eps=0.00100000001)
    print(method.__name__, 'начальная длина:', 4)
    previous = 4
    for k, step in enumerate(answer['history'], 1):
        length = step['b'] - step['a']
        print('Шаг:', k, 'L:', length, 'L/L предыдущего:', length / previous)
        previous = length
    print('Остановка:', answer['reason'])
