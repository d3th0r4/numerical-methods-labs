def value(f, cache, x):
    if x not in cache:
        cache[x] = f(x)
    return cache[x]

def start(f, a, b, eps, budget):
    if a >= b or (eps is None) == (budget is None):
        raise ValueError('Нужен отрезок и один режим: eps либо budget')
    if eps is not None and eps <= 0 or budget is not None and budget < 3:
        raise ValueError('Требуется eps > 0 или бюджет от 3')
    return {a: f(a), b: f(b)}

def result(f, cache, a, b, history, reason):
    x = (a + b) / 2
    fx = value(f, cache, x)
    return dict(x=x, fx=fx, a=a, b=b, length=b-a, iterations=len(history),
                nf=len(cache), reason=reason, history=history)

def step(history, a, b, c, d, fc, fd, kind):
    history.append(dict(a=a, b=b, c=c, d=d, fc=fc, fd=fd, kind=kind))

def can_compare(cache, c, d, budget):
    if budget is None:
        return True
    needed = 0
    if c not in cache:
        needed += 1
    if d not in cache and d != c:
        needed += 1
    return len(cache) + needed + 1 <= budget
