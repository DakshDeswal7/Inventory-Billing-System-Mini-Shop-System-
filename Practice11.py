nums = [1, 2, 3, 2, 4, 5, 1, 6, 6]

unique = set()
duplicates = set()

for n in nums:
    if n in unique:
        duplicates.add(n)
    else:
        unique.add(n)

print(duplicates)