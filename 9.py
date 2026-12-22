while True:
    try:
        n = int(input("请输入整数："))
        break                 # 转换成功 → 结束询问
    except ValueError:
        print("请输入数字，请重新输入")

print(n)


