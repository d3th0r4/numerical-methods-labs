from methods import count_naive, count_fastpow, count_iter

print("a b c | naive fastpow iter")
for a, b, c in [(2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1)]:
    print(a, b, c, "|", count_naive(a, b, c), count_fastpow(a, b, c), count_iter(a, b, c))
