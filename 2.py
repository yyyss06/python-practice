text = "  Keep Learning, Keep Growing!  "
new_text1 = len(text.strip())
print(new_text1)

new_text2 = (text.lower())
a = 0
for x in new_text2:
    if x == "e":
        a = a + 1
print(f"小写后整句为{new_text2}，其中e出现的次数为{a}")

new_text3 = (text.split())
print(new_text3)
print(len(new_text3))

print("-".join(new_text3))

print("learn" in (new_text2))