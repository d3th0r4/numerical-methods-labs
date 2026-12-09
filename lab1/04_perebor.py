from methods import count_iter, condition

hist = [0] * 51
shares = []
maximum = -1
stable = None
for b in range(2, 51):
    changed = 0
    for a in range(b):
        for c in range(b):
            n = count_iter(a, b, c)
            hist[n] += 1
            k = condition(a, b, c)
            if k > maximum:
                maximum = k
                point = (a, b, c)
            if k > 0:
                changed += 1
            elif b > 2 and stable is None:
                stable = (a, b, c)
    shares.append(changed / (b*b))

print("N = 0:", hist[0], "N >= 2:", sum(hist[2:]))
print("Максимум:", maximum, point, "Устойчивая точка:", stable)
