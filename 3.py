def grade(score):
    if score > 100 or score < 0:
        return "无效"
    elif score >= 90:
        return "优秀"
    elif score >= 75:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
a = [95, 80, 60, 59, -5, 101]
for x in a:
    x = grade(x)
    print(f"{x}\r")