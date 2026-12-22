b = 0
while True:
    a = int(input("请输入数字: "))
    b = b + 1
    if a == 27:
        print("猜对了")
        break
    elif a > 27:
        print("大了")
        continue
    elif a < 27:
        print("小了")
        continue
print(f"一共猜了{b}次")