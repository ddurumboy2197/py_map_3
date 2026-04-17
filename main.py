a = [1, 2, 3, 4]
b = [5, 6, 7, 8]
sums = list(map(lambda x, y: x + y, a, b))
print(sums)  # [6, 8, 10, 12]

nums = [-4, -7, 2, -1, 5]
positive = list(map(abs, nums))
print(positive)  # [4, 7, 2, 1, 5]
