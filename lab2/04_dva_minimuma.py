from functions import g
from methods import grid, dichotomy, golden, fibonacci

for a in [-2, 0.5]:
    print('Исходный отрезок:', a, 2)
    for method in [grid, dichotomy, golden, fibonacci]:
        ans = method(g, a, 2, eps=0.0001)
        print(method.__name__, 'итог:', ans['x'], 'L:', ans['length'],
              'Ex:', abs(ans['x']-1.2), 'Ef:', ans['fx'], 'Nf:', ans['nf'], ans['reason'])
        if method == grid:
            continue
        lost = False
        for i, step in enumerate(ans['history'], 1):
            print('Шаг:', i, 'интервал:', step['a'], step['b'])
            if not lost and not step['a'] <= 1.2 <= step['b']:
                print('Потеряли минимум:', step['c'], step['d'], step['fc'], step['fd'])
                lost = True
