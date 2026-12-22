try:
    open("not_exist.json", "r")
except FileNotFoundError:
    print("错误")

try:
    d = {"a": 1}
    print(d["b"])
except KeyError:
    print("错误")
