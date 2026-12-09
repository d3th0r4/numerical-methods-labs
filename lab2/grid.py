from common import value, start, result
from math import ceil


def grid(f, a, b, eps=None, budget=None):
    cache = start(f, a, b, eps, budget)
    if eps is not None:
        if b - a <= 2 * eps:
            return result(f, cache, a, b, [], 'длина ≤ 2e')
        intervals = ceil((b - a) / eps) + 1
        if intervals + 2 > 100000:
            return dict(x=None, fx=None, a=a, b=b, length=None, iterations=0, nf=2,
                        reason='превышен лимит', nodes=intervals+1, history=[])
    else:
        intervals = budget - 2
    nodes = []
    for i in range(intervals + 1):
        nodes.append(a + (b-a)*i/intervals)
    nodes[0], nodes[-1] = a, b
    best = 0
    for i in range(len(nodes)):
        if value(f, cache, nodes[i]) < value(f, cache, nodes[best]):
            best = i
    left = nodes[max(0, best-1)]
    right = nodes[min(intervals, best+1)]
    samples = []
    for x in nodes:
        samples.append((x, cache[x]))
    history = [dict(a=left, b=right, kind="сетка", best=best, samples=samples)]
    reason = 'бюджет'
    if eps is not None:
        reason = 'длина ≤ 2e' if right - left <= 2*eps else 'округление'
    answer = result(f, cache, left, right, history, reason)
    answer['nodes'] = len(nodes)
    return answer
