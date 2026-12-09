from common import value, start, result, step
from math import sqrt

GOLD = (sqrt(5) - 1) / 2
from math import ulp


def brent(f, a, b, eps):
    cache = start(f, a, b, eps, None)
    x = (a+b)/2
    w, v = a, b
    fx = value(f, cache, x)
    fw, fv = cache[w], cache[v]
    previous_distance = b-a
    history = []
    reason = 'длина ≤ 2e'
    while b-a > 2*eps:
        gap = max(eps/8, 4*ulp(x))
        kind = 'золотой'
        if x != w and x != v and w != v:
            slope1 = (fw-fx)/(w-x)
            slope2 = (fv-fx)/(v-x)
            curvature = (slope2-slope1)/(v-w)
            if curvature > 0:
                linear = slope1 - curvature*(w-x)
                candidate = x - linear/(2*curvature)
                if a+gap < candidate < b-gap and abs(candidate-x) < previous_distance/2:
                    u = candidate
                    kind = 'парабола'
        if kind == 'золотой':
            if x-a > b-x:
                u = x - (1-GOLD)*(x-a)
            else:
                u = x + (1-GOLD)*(b-x)
        if abs(u-x) < gap:
            if u < x or (u == x and x-a > b-x):
                u = x-gap
            else:
                u = x+gap
        if not a < u < b or u == x:
            reason = 'округление'
            break
        previous_distance = abs(u-x)
        fu = value(f, cache, u)
        old_x, old_fx = x, fx
        if fu < fx or (fu == fx and u < x):
            if u < x:
                b = x
            else:
                a = x
            v, fv = w, fw
            w, fw = x, fx
            x, fx = u, fu
        else:
            if u < x:
                a = u
            else:
                b = u
            if fu <= fw or w == x:
                v, fv = w, fw
                w, fw = u, fu
            elif fu <= fv or v == x or v == w:
                v, fv = u, fu
        step(history, a, b, old_x, u, old_fx, fu, kind)
    return result(f, cache, a, b, history, reason)
