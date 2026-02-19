nums = [1, 2, 3, 1, 3, 4, 5, 3]

unique_nums = []
[unique_nums.append(x) for x in nums if x not in unique_nums]

print(unique_nums)