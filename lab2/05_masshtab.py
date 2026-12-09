from functions import f3, f5
from golden import golden

for f in [f3, f5]:
    for A in [1e-12, 1, 1e12]:
        for B in [0, 1e16]:
            def scaled(x):
                return A*f(x) + B

            ans = golden(scaled,-2,2,eps=1e-6)
            x = ans["x"]
            print(f.__name__, A, B, x, ans["a"], ans["b"], ans["nf"],
                  "Ex", abs(x-0.37), "Ef исходной функции", f(x))
            for i, step in enumerate(ans["history"], 1):
                c, d = step["c"], step["d"]
                if (f(c) <= f(d)) != (step["fc"] <= step["fd"]):
                    print("Первое изменение сравнения:", i, c, d, f(c), f(d), step["fc"], step["fd"])
                    break
