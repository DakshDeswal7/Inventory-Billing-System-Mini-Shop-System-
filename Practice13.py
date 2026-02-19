def fibonacci1(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci1(n - 1) + fibonacci1(n - 2)

print(fibonacci1(7))

fibonacci2 = lambda n: n if n <= 1 else fibonacci2(n - 1) + fibonacci2(n - 2)

print(fibonacci2(7))