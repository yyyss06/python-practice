nums = [4, -2, 7, 0, 9, 7, 3]
a = 0
b = 0
for i in nums:
    if i >= 0:
        a = a + i
        b = b + 1
print(f"总和是{a}，个数是{b}")

max_n = nums[0]
for n in nums:
    if n > max_n:
        max_n = n
print(f"最大值{max_n}下标{nums.index(max_n)}")

new_nums = []
for x in nums:
    if x > 5:
        new_nums.append(x)
print(new_nums)