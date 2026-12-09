from common import value, start, result, step, can_compare
from math import sqrt

GOLD = (sqrt(5) - 1) / 2


def golden(f, a, b, eps=None, budget=None):
    cache = start(f, a, b, eps, budget)
    c = b - GOLD*(b-a)
    d = a + GOLD*(b-a)
    history = []
    reason = 'длина ≤ 2ε'
    while eps is None or b-a > 2*eps:
        if not a < c < d < b:
            reason = 'округление'
            break
        if not can_compare(cache, c, d, budget):
            reason = 'бюджет'
            break
        fc, fd = value(f, cache, c), value(f, cache, d)
        if fc <= fd:
            b = d
            step(history, a, b, c, d, fc, fd, 'золотое сечение')
            d = c
            c = b - GOLD*(b-a)
        else:
            a = c
            step(history, a, b, c, d, fc, fd, 'золотое сечение')
            c = d
            d = a + GOLD*(b-a)
    return result(f, cache, a, b, history, reason)
