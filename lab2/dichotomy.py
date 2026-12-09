from common import value, start, result, step, can_compare


def dichotomy(f, a, b, eps=None, budget=None, delta=None):
    cache = start(f, a, b, eps, budget)
    if delta is None:
        if eps is None:
            delta = (b-a)*1e-9
        else:
            delta = eps/4
    if delta <= 0:
        raise ValueError('delta должна быть положительной')
    history = []
    reason = 'длина ≤ 2e'
    while eps is None or b-a > 2*eps:
        middle = (a+b)/2
        c, d = middle-delta, middle+delta
        if not a < c < d < b:
            reason = 'предел шага или округление'
            break
        if not can_compare(cache, c, d, budget):
            reason = 'бюджет'
            break
        fc, fd = value(f, cache, c), value(f, cache, d)
        if fc <= fd:
            b = d
        else:
            a = c
        step(history, a, b, c, d, fc, fd, 'дихотомия')
    return result(f, cache, a, b, history, reason)
