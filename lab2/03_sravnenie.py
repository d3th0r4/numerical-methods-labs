from functions import f1, f2, f3, f4, f5, f6, constant, edge
from methods import grid, dichotomy, golden, fibonacci


def show(f, method, answer, left, right, minimum):
    x = answer['x']
    if x is None:
        print(f.__name__, method.__name__, 'узлов:', answer['nodes'],
              'Nf:', answer['nf'], 'остановка:', answer['reason'])
        return
    ex = max(left - x, 0, x - right)
    ef = answer['fx'] - minimum
    print(f.__name__, method.__name__, 'Nf:', answer['nf'], 'L:', answer['length'],
          'x:', x, 'Ex:', ex, 'Ef:', ef, 'остановка:', answer['reason'])


methods = [grid, dichotomy, golden, fibonacci]
for f, left, right, minimum in [(f1, -2, -2, -2), (f2, 2, 2, -2),
                               (f3, .37, .37, 0), (f4, .37, .37, 0),
                               (f5, .37, .37, 0), (f6, .37-.4, .37+.4, 0),
                               (constant, -2, 2, 1), (edge, 2, 2, 0)]:
    eps_list = [0.01, 0.0001, 0.000001]
    if f == constant or f == edge:
        eps_list = [0.0001]
    for eps in eps_list:
        print('Точность:', eps)
        for method in methods:
            answer = method(f, -2, 2, eps=eps)
            show(f, method, answer, left, right, minimum)

for f, left, right in [(f3, .37, .37), (f6, .37-.4, .37+.4)]:
    for budget in [10, 20, 40]:
        print('Бюджет:', budget)
        for method in methods:
            answer = method(f, -2, 2, budget=budget)
            show(f, method, answer, left, right, 0)
