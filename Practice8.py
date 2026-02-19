nums = [10, 20, 30, 40, 30]

unique_nums = list(set(nums))
unique_nums.sort()

second_largest = unique_nums[-2]
print(second_largest)