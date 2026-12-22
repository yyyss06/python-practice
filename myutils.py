def add(a, b):
    return a + b

def avg(records):
    total = 0
    for x in records:
        total = total + x
    return total / len(records)

if __name__ == "__main__":
    print("测试：", add(2, 3))
    print("测试：", avg([1, 3, 5]))
    # 这是第二次提交前的修改