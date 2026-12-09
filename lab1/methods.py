def count_naive(a, b, c):
    count = 0
    for y in range(b):
        result = 1
        for i in range(y):
            result = (result * a) % b
        if result == c:
            count += 1
    return count


def count_fastpow(a, b, c):
    count = 0
    for y in range(b):
        result = pow(a, y, b)
        if result == c:
            count += 1
    return count


def count_iter(a, b, c):
    count = 0
    result = 1
    for y in range(b):
        if result == c:
            count += 1
        result = (result * a) % b
    return count


def exponents(b):
    values = set()
    for i in range(500):
        y = i * (b - 1) // 499
        values.add(y)
    return values


def count_sp_naive(a, b, c):
    count = 0
    for y in exponents(b):
        result = 1
        for i in range(y):
            result = (result * a) % b
        if result == c:
            count += 1
    return count


def count_sp_fastpow(a, b, c):
    count = 0
    for y in exponents(b):
        if pow(a, y, b) == c:
            count += 1
    return count


def count_sp_iter(a, b, c):
    selected = exponents(b)
    result = 1
    count = 0
    for y in range(b):
        if y in selected and result == c:
            count += 1
        result = (result * a) % b
    return count


def neighbors(a, b, c):
    points = {}
    for sign, step in [('-', -1), ('+', 1)]:
        points['a' + sign] = ((a + step) % b, b, c)
        points['c' + sign] = (a, b, (c + step) % b)
        new_b = b + step
        if new_b >= 2:
            points['b' + sign] = (a % new_b, new_b, c % new_b)
    return points


def sensitivity(p, q, n, new_n):
    input_change = 0
    for i in range(3):
        change = abs(q[i] - p[i]) / max(abs(p[i]), 1)
        input_change = max(input_change, change)
    if input_change == 0:
        return None
    output_change = abs(new_n - n) / max(n, 1)
    return output_change / input_change


def condition(a, b, c, counter=count_iter):
    p = (a, b, c)
    n = counter(a, b, c)
    maximum = 0
    for q in neighbors(a, b, c).values():
        new_a, new_b, new_c = q
        new_n = counter(new_a, new_b, new_c)
        s = sensitivity(p, q, n, new_n)
        if s is not None:
            maximum = max(maximum, s)
    return maximum

