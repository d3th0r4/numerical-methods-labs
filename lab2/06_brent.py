from functions import f3, f4, f5
from methods import brent, golden

for f in [f3, f4, f5]:
    for eps in [0.0001, 0.000001]:
        for method in [brent, golden]:
            ans = method(f,-2,2,eps=eps)
            print(f.__name__, method.__name__, eps, "Ex", abs(ans["x"]-0.37),
                  "Ef", ans["fx"], "Nf", ans["nf"], "L", ans["length"], ans["reason"])
            if method == brent:
                for step in ans["history"]:
                    print(step["kind"], step["a"], step["b"])
