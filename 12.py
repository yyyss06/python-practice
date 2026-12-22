def safe_divide(a,b):
    try:
        result = a / b
        print(f"结果是{result}")
    except ZeroDivisionError:
        print("不能除以0")
    finally:
        print("计算结束")

while True:
    a = int(input("请输入除数,输入-1退出： "))
    if a == -1:
        break
    b = int(input("请输入被除数： "))
    safe_divide(a,b)
