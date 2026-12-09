def f1(x):
    return x

def f2(x):
    return -x

def f3(x):
    return (x - 0.37)**2

def f4(x):
    return abs(x - 0.37)

def f5(x):
    return (x - 0.37)**4

def f6(x):
    return max(abs(x - 0.37) - 0.4, 0)**2

def constant(x):
    return 1

def edge(x):
    return (x - 2)**2

def g(x):
    return min((x - 1.2)**2, (x + 0.8)**2 + 0.15)
