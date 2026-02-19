def factorial1(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial1(n - 1)

result = factorial1(5)
print(result)



factorial2 = lambda n: 1 if n == 0 or n == 1 else n * factorial2(n - 1)

print(factorial2(7))