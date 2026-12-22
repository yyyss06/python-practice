nums = [1, 2, 2, 3, 1, 4, 3, 5]
unique = []
for num in nums:
    if num not in unique:
        unique.append(num)
print(unique)

