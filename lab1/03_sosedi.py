from methods import count_iter, neighbors, sensitivity, condition

print("a b c|N| c+ c- a+ a- b+ b-")
for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            near = neighbors(a, b, c)
            answers = []
            for direction in ["c+", "c-", "a+", "a-", "b+", "b-"]:
                new_a, new_b, new_c = near[direction]
                answers.append(count_iter(new_a, new_b, new_c))
            print(a, b, c, count_iter(a, b, c), answers)

for p in [(2,7,0), (2,7,1), (2,7,3), (3,7,2), (3,11,1),
          (0,7,0), (0,7,1), (1,13,1), (5,17,3), (2,13,5)]:
    a, b, c = p
    print(p, "N =", count_iter(a,b,c), "κ =", condition(a,b,c))

for p in [(2,7,0), (2,7,3), (3,11,0)]:
    a, b, c = p
    q = (a, b, c+1)
    n = count_iter(a,b,c)
    new_n = count_iter(a,b,c+1)
    print(p, q, n, new_n, "S =", sensitivity(p,q,n,new_n))
