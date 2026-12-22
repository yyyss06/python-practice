while True:
    try:
        a = int(input("请输入"))
        print(f"{10 / a:.2f}")
        break
    except ZeroDivisionError:
        print("不能除0")
