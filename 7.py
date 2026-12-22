def char_count(text):
    text = text.lower().replace(" ", "")
    counts = {}
    for c in text:
        if c not in counts:
            counts[c] = 1
        else:
            counts[c] += 1
    return counts
print(char_count("Hello World"))





