num = 123
rev = 0

rev = (rev * 10) + (num % 10)
num = num // 10

rev = (rev * 10) + (num % 10)
num = num // 10

rev = (rev * 10) + (num % 10)
num = num // 10

print(rev)