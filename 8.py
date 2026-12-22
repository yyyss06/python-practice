import json
records = [1.0, 2.0, 3.0]
with open('records.json', 'w',encoding="utf-8") as f:
    json.dump(records, f)
print("已保存")
with open('records.json','r',encoding="utf=8") as f:
    data1 = json.load(f)

sum_h = 0
for h in data1:
     sum_h = sum_h + h

print(data1)

print(f"总时长为{sum_h}")

print(type(data1))

profile = {"name": "ljh", "days": 3, "records": [1.0, 2.0, 3.0]}
with open('profile.json','w',encoding="utf-8") as f:
    json.dump(profile, f, ensure_ascii=False, indent=2)
with open('profile.json','r',encoding="utf-8") as f:
    data2 = json.load(f)
print(data2)


