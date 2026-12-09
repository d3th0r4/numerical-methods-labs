from common import value, start, result, step, can_compare


def fibonacci(f, a, b, eps=None, budget=None):
    cache = start(f, a, b, eps, budget)
    history = []
    if eps is not None and b-a <= 2*eps:
        return result(f, cache, a, b, history, 'длина ≤ 2e')
    if budget is not None and budget < 5:
        return result(f, cache, a, b, history, 'бюджет')
    numbers = [0, 1, 1, 2]
    if budget is None:
        target = 1.001*(b-a)/(2*eps)
        while numbers[-1] < target:
            numbers.append(numbers[-1] + numbers[-2])
    else:
        while len(numbers)-1 < budget-2:
            numbers.append(numbers[-1] + numbers[-2])
    m = len(numbers)-1
    c = a + numbers[m-2]/numbers[m]*(b-a)
    d = a + numbers[m-1]/numbers[m]*(b-a)
    middle = c
    reason = 'бюджет'
    while m >= 3:
        if m == 3:
            c, d = middle, middle + (b-a)*0.0001
        if not a < c < d < b:
            reason = 'округление'
            break
        if not can_compare(cache, c, d, budget):
            break
        fc, fd = value(f, cache, c), value(f, cache, d)
        if fc <= fd:
            b = d
            middle = c
        else:
            a = c
            middle = d
        step(history, a, b, c, d, fc, fd, 'финал Фибоначчи' if m == 3 else 'Фибоначчи')
        if eps is not None and b-a <= 2*eps:
            reason = 'длина ≤ 2e'
            break
        m -= 1
        if m >= 4 and fc <= fd:
            d = middle
            c = a + numbers[m-2]/numbers[m]*(b-a)
        elif m >= 4:
            c = middle
            d = a + numbers[m-1]/numbers[m]*(b-a)
    if eps is not None and reason == 'бюджет':
        reason = 'округление'
    return result(f, cache, a, b, history, reason)
